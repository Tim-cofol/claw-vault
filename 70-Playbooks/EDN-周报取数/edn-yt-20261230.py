#!/usr/bin/env python3
"""EDN 2026-12-30 YouTube discovery: query YouTube search directly (Tavily quota exhausted)."""
import json, re, subprocess, time, sys, urllib.parse

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
OUT = "/root/.hermes/cache/scratch/edn-yt-20261230"
import os
os.makedirs(OUT, exist_ok=True)

QUERIES = [
    ("cisco", "Cisco Live 2026 Melbourne keynote"),
    ("cisco_ai", "Cisco AI networking agentic"),
    ("aruba", "Aruba Atmosphere 2026 session"),
    ("mist", "Juniper Mist AI campus"),
    ("arista", "Arista CloudVision agentic AI"),
    ("huawei", "Huawei Enterprise network campus fabric"),
    ("h3c", "H3C network AI"),
    ("extreme", "Extreme Networks cloud managed networking"),
    ("fortinet", "Fortinet Accelerate 2026 SASE"),
    ("zscaler", "Zscaler ZenithLive zero trust"),
    ("paloalto", "Palo Alto Networks Ignite 2026"),
    ("nile", "Nile Networks NaaS"),
    ("gartner", "Gartner network AI operations forecast"),
    ("naas", "network as a service AI programmable connectivity"),
    ("agentic_ops", "agentic AI network automation observability"),
]

def fetch(url):
    r = subprocess.run(["curl","-sSL","--max-time","45","-H","Cookie: CONSENT=YES+cb","-H",f"User-Agent: {UA}",url],
                       capture_output=True, text=True, errors="ignore")
    return r.stdout

def parse_results(html):
    """Extract videoId + title + relative published time from ytInitialData."""
    out = []
    # find all videoRenderer blocks
    for m in re.finditer(r'"videoRenderer":\{', html):
        blk = html[m.start():m.start()+4000]
        vid = re.search(r'"videoId":"([\w-]{11})"', blk)
        if not vid: continue
        title = re.search(r'"title":\{"runs":\[\{"text":"(.*?)"\}', blk) or re.search(r'"title":\{"simpleText":"(.*?)"\}', blk)
        rel = re.search(r'"publishedTimeText":\{"simpleText":"(.*?)"\}', blk)
        views = re.search(r'"viewCountText":\{"simpleText":"(.*?)"\}', blk)
        length = re.search(r'"lengthText":\{"simpleText":"(.*?)"\}', blk)
        ch = re.search(r'"ownerText":\{"runs":\[\{"text":"(.*?)"\}', blk)
        out.append({
            "vid": vid.group(1),
            "title": (title.group(1) if title else "").encode().decode("unicode_escape", "ignore"),
            "relative": rel.group(1) if rel else "",
            "views": views.group(1) if views else "",
            "length": length.group(1) if length else "",
            "channel": ch.group(1) if ch else "",
        })
        if len(out) >= 12: break
    return out

def fetch_date(vid):
    html = fetch(f"https://www.youtube.com/watch?v={vid}")
    d = re.search(r'"dateText":\{"simpleText":"([^"]+)"', html)
    full = re.search(r'"shortDescription":"(.*?)","', html)
    return (d.group(1) if d else ""), html

def to_iso(ds):
    from datetime import datetime, timezone, timedelta
    ds = ds.replace("Streamed live on ", "").replace("Premiered on ", "").replace("Streamed on ", "")
    ds = ds.replace("Dec ", "2026-12-").replace("Nov ", "2026-11-")
    try:
        d = datetime.strptime(ds, "%Y-%m-%d, %Y").strftime("%Y-%m-%d")
    except Exception:
        try:
            d = datetime.strptime(ds, "%Y-%m-%d").strftime("%Y-%m-%d")
        except Exception:
            return None
    return d

LO, HI = "2026-12-24", "2026-12-30"
all_v = {}
for slug, q in QUERIES:
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + "&sp=CAI%253D"
    html = fetch(url)
    res = parse_results(html)
    n = 0
    for r in res:
        if r["vid"] in all_v: continue
        r["query"] = slug
        r["qtext"] = q
        all_v[r["vid"]] = r
        n += 1
    print(f"{slug}: parsed {len(res)}")
    time.sleep(1.0)

print("total unique candidates:", len(all_v))
json.dump(all_v, open(f"{OUT}/candidates.json", "w"), ensure_ascii=False, indent=2)
