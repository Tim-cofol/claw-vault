#!/usr/bin/env python3
"""Inject generated evidence map + YouTube/X sections into the EDN report body.

Reusable across weeks: reads the data-asset JSON produced by build_asset.py
plus the hand-written narrative body, and emits the final report markdown.
"""
import json
import os
import sys

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-12-23"
OUT_DIR = "/root/.hermes/cron/output/edn-insight-data"
asset = json.load(open(os.path.join(OUT_DIR, f"{DAY}.json"), encoding="utf-8"))
body = open(os.path.join(OUT_DIR, f"{DAY}-report-body.md"), encoding="utf-8").read()

# ---------- evidence map ----------
rows = []
for vendor, hits in asset["vendors"].items():
    for h in hits:
        rows.append({
            "date": h.get("date", ""), "vendor": h.get("vendor", ""),
            "domain": h.get("domain", ""), "dimension": h.get("dimension", ""),
            "source_type": h.get("source_type", ""), "confidence": h.get("confidence", ""),
            "title": h.get("title", ""), "url": h.get("url", ""),
        })
rows.sort(key=lambda r: (r["date"] or "", r["vendor"] or ""), reverse=True)

lines = [
    f"**共 {len(rows)} 条证据 / {asset['unique_urls']} 个独立来源 URL / {asset['core_vendor_coverage']} 家核心厂商全覆盖。**",
    "下表按日期倒序。「来源类型」中 official/docs=厂商一手，media=媒体可复核报道，analyst=分析师，financial=证券披露/市场数据，newsroom=厂商供稿的第三方发布，blog=厂商博客。",
    "",
    "| 日期 | 厂商 | 领域 | 维度 | 来源类型 | 置信度 | 标题 | 链接 |",
    "|---|---|---|---|---|---|---|---|",
]
for r in rows:
    title = (r["title"] or "").replace("|", "\\|").replace("\n", " ")
    dom = (r["domain"] or "").replace("|", "\\|")
    lines.append(
        f"| {r['date']} | {r['vendor']} | {dom} | {r['dimension']} | {r['source_type']} | "
        f"{r['confidence']} | {title} | [链接]({r['url']}) |"
    )

# ---------- youtube ----------
ys = asset.get("youtube_signals", [])
yt = [
    f"**共 {len(ys)} 条，全部为英文，watch 页内嵌字幕（SupaData 429 导致无法取原生 transcript）。**",
    "",
    "| # | 视频标题 | 频道 | 日期 | 相关度 | 关键信号 | 字幕 | 链接 |",
    "|---|---|---|---|---|---|---|---|",
]
for v in ys:
    s = (v.get("summary") or "").replace("|", "\\|")
    yt.append(
        f"| {v.get('rank')} | {v.get('title')} | {v.get('channel')} | {v.get('date')} | "
        f"{v.get('relevance_score')}/5 | {s} | {'有' if v.get('transcript') else '无'} | [watch]({v.get('url')}) |"
    )

# ---------- x ----------
xs = asset.get("x_signals", [])
xt = [
    f"**共 {len(xs)} 条（上限 5）。** 均为 Fortinet 官方账号单帖，按 §2.E 触发条件（Tavily 已命中产品信号后补抓原帖正文与时间戳）执行；**未抓任何 profile 时间线**。",
    "",
]
for x in xs:
    m = x.get("metrics") or {}
    mt = f"likes={m.get('likes')}, retweets={m.get('retweets')}, replies={m.get('replies')}"
    xt.append(
        f"- **{x.get('handle')}** | `{x.get('post_id')}` | {x.get('timestamp')} | "
        f"相关度 {x.get('relevance_score')}/5 | EDN 关联 `{x.get('edn_link')}`\n"
        f"  - 原文摘要：{x.get('text')}\n"
        f"  - 互动数：{mt}（web_extract 取不到细分数，留 null，未由观看数反推；回复区补查未返回正文，不判定无回复）\n"
        f"  - 链接：{x.get('url')}"
    )

# ---------- inject ----------
assert "<!--EVIDENCE_MAP-->" in body, "evidence map marker missing"
body = body.replace("<!--EVIDENCE_MAP-->", "\n".join(lines))

anchor = "---\n\n## 1. 执行结论"
assert anchor in body, "section-1 anchor missing"
extra = (
    "---\n\n## YouTube 高价值视频（本周 top %d）\n\n" % len(ys)
    + "\n".join(yt)
    + "\n\n---\n\n## X 高价值帖子（本周 top %d）\n\n" % len(xs)
    + "\n".join(xt)
    + "\n\n"
)
body = body.replace(anchor, extra + anchor, 1)

# fix doc-id typo guard
body = body.replace("Qe1dd7O7XoCAZ9xBeNUc3meNUc3meLnch", "Qe1dd7O7XoCAZ9xBeNUc3meLnch")

out = os.path.join(OUT_DIR, f"{DAY}-report.md")
open(out, "w", encoding="utf-8").write(body)
print(json.dumps({
    "out": out, "chars": len(body), "evidence_rows": len(rows),
    "yt": len(ys), "x": len(xs),
    "has_sections": [s for s in ["## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7.", "## 8.", "## 9."] if s in body],
}, ensure_ascii=False, indent=2))
