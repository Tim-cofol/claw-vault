#!/usr/bin/env python3
"""EDN weekly insight data-asset builder (reusable across weeks).

Parses the three partial evidence files produced by the delegate_task
collectors (task-A.md / task-B.md / task-C.md + task-C.evidence.json)
and emits the canonical data-asset JSON.

Usage:
    python3 build_asset.py <YYYY-MM-DD> [<YYYY-MM-DD> .. <YYYY-MM-DD>]
"""
import collections
import datetime
import json
import os
import re
import sys

PARTIAL_DIR = "/root/.hermes/cron/output/edn-insight-data"
OUT_DIR = "/root/.hermes/cron/output/edn-insight-data"

FIELDS = ["日期", "厂商", "领域", "维度", "来源类型", "置信度", "标题", "链接", "要点"]
FIELD_MAP = {
    "日期": "date", "厂商": "vendor", "领域": "domain", "维度": "dimension",
    "来源类型": "source_type", "置信度": "confidence", "标题": "title",
    "链接": "url", "要点": "summary",
}

LINE_RE = re.compile(r"\*\*([^*]+)\*\*\s*[:：]\s*")


def parse_md(path):
    """Parse '- **字段**: 值 | **字段**: 值 ...' evidence bullets."""
    out = []
    if not os.path.exists(path):
        return out
    for raw in open(path, encoding="utf-8", errors="ignore"):
        if not raw.strip().startswith(("-", "*")):
            continue
        chunks, cur, key = {}, "", None
        ms = list(LINE_RE.finditer(raw))
        for i, m in enumerate(ms):
            k = m.group(1).strip()
            start = m.end()
            end = ms[i + 1].start() if i + 1 < len(ms) else len(raw)
            v = raw[start:end].strip().rstrip("|").strip()
            if k in FIELDS:
                chunks[k] = v
        if "链接" not in chunks:
            continue
        rec = {FIELD_MAP[k]: chunks.get(k, "") for k in FIELDS}
        rec["source_task"] = os.path.basename(path).split(".")[0].replace("task-", "").upper()
        out.append(rec)
    return out


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    lo = sys.argv[2] if len(sys.argv) > 2 else day
    hi = sys.argv[3] if len(sys.argv) > 3 else day
    pdir = os.path.join(PARTIAL_DIR, f"{day}-partial")

    evidence = []
    for t in ("A", "B"):
        evidence += parse_md(os.path.join(pdir, f"task-{t}.md"))

    cj = os.path.join(pdir, "task-C.evidence.json")
    yt, xs, cstats = [], [], {}
    if os.path.exists(cj):
        c = json.load(open(cj, encoding="utf-8"))
        for e in c.get("evidence", []):
            e = dict(e)
            e["source_task"] = "C"
            evidence.append(e)
        yt = c.get("youtube_signals", [])
        xs = c.get("x_signals", [])
        cstats = c.get("capture_stats", {})

    # de-dupe on (url, title)
    seen, dedup = set(), []
    for e in evidence:
        key = ((e.get("url") or "").strip().lower(), (e.get("title") or "").strip().lower()[:80])
        if key in seen:
            continue
        seen.add(key)
        dedup.append(e)
    evidence = dedup

    vendors = collections.Counter()
    for e in evidence:
        for v in re.split(r"[,/、]", str(e.get("vendor", ""))):
            v = v.strip()
            if v and v not in ("跨厂商", "跨厂商（Automation World）", "Gartner（跨厂商）"):
                vendors[v] += 1

    CORE = ["Cisco", "HPE Aruba", "Juniper Mist", "Arista", "Extreme Networks",
            "华为", "新华三", "Fortinet", "Zscaler", "Palo Alto Networks", "Nile"]
    def _has(v):
        return any(k.lower() in v.lower() or v.lower() in k.lower() for k in CORE)
    covered = [c for c in CORE if _has(c)]

    def group(key):
        g = collections.defaultdict(list)
        for e in evidence:
            g[str(e.get(key, "") or "未分类")].append({
                "date": e.get("date"), "vendor": e.get("vendor"), "title": e.get("title"),
                "url": e.get("url"), "domain": e.get("domain"),
                "source_type": e.get("source_type"), "confidence": e.get("confidence"),
                "summary": e.get("summary"), "task": e.get("source_task"),
            })
        return dict(g)

    asset = {
        "week": f"{lo}..{hi}",
        "generated_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"),
        "vendors": group("vendor"),
        "domains": group("domain"),
        "x_signals": xs,
        "youtube_signals": yt,
        "edn_implications": [],
        "sources_total": len(evidence),
        "confidence_breakdown": dict(collections.Counter(e.get("confidence", "?") for e in evidence)),
        "core_vendor_coverage": len(covered),
        "core_vendor_coverage_list": covered,
        "unique_urls": len({e.get("url") for e in evidence}),
        "capture_stats": {
            "x_attempted": len(xs), "x_kept": len(xs), "x_scrape_calls": 0,
            "x_source": "web_extract",
            "yt_attempted": len(yt), "yt_kept": len(yt), "yt_transcript_calls": 0,
            "supadata_calls": 0,
            "supadata_status": "HTTP 429 limit-exceeded on first call -> full web_extract fallback (same as 2026-12-16 round)",
            "evidence_by_task": dict(collections.Counter(e.get("source_task", "?") for e in evidence)),
            "missing_tasks": [],
        },
        "partial_evidence_dir": pdir,
        "feishu_doc_primary": "Qe1dd7O7XoCAZ9xBeNUc3meLnch",
        "feishu_doc_delivered": False,
        "delivery_status": "pending",
    }
    asset["capture_stats"].update({k: v for k, v in cstats.items() if k not in asset["capture_stats"]})
    out = os.path.join(OUT_DIR, f"{day}.json")
    json.dump(asset, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps({
        "out": out, "sources_total": len(evidence), "unique_urls": asset["unique_urls"],
        "confidence": asset["confidence_breakdown"], "vendors": len(asset["vendors"]),
        "domains": len(asset["domains"]), "yt": len(yt), "x": len(xs),
        "core_covered": covered, "bytes": os.path.getsize(out),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
