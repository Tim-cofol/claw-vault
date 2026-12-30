#!/usr/bin/env python3
"""EDN 2026-12-30 YouTube discovery via channel /videos pages (recent uploads)."""
import json, re, subprocess, time, urllib.parse, os
from datetime import datetime

OUT = "/root/.hermes/cache/scratch/edn-yt-20261230"
os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

CHANNELS = {
 "Cisco": "@Cisco",
 "HPE Aruba": "@hperearuba",
 "Juniper Mist": "@JuniperNetworks",
 "Arista": "@AristaNetworks",
 "Huawei Enterprise": "@HuaweiEnterprise",
 "H3C": "@H3CTech",
 "Extreme Networks": "@extremenetworks",
 "Fortinet": "@Fortinet",
 "Zscaler": "@zscaler",
 "Palo Alto Networks": "@PaloAltoNetworks",
 "Nile": "@nilesecure",
 "Gartner": "@gartner",
 "Forrester": "@forrester",
 "IDC": "@idc",
}

def fetch(url):
    r = subprocess.run(["curl","-sSL","--max-time","40","-H","Cookie: CONSENT=YES+cb","-H",f"User-Agent: {UA}",url],
                       capture_output=True, text=True, errors="ignore")
    return r.stdout

def parse_grid(html, chan):
    out = []
    for m in re.finditer(r'"videoRenderer":\{', html):
        blk = html[m.start():m.start()+3500]
        vid = re.search(r'"videoId":"([\w-]{11})"', blk)
        if not vid: continue
        title = re.search(r'"title":\{"runs":\[\{"text":"(.*?)"\}', blk) or re.search(r'"title":\{"simpleText":"(.*?)"\}', blk)
        rel = re.search(r'"publishedTimeText":\{"simpleText":"(.*?)"\}', blk)
        views = re.search(r'"viewCountText":\{"simpleText":"(.*?)"\}', blk)
        length = re.search(r'"lengthText":\{"simpleText":"(.*?)"\}', blk)
        out.append({
            "vid": vid.group(1),
            "title": (title.group(1) if title else ""),
            "relative": rel.group(1) if rel else "",
            "views": views.group(1) if views else "",
            "length": length.group(1) if length else "",
            "owner": chan,
        })
        if len(out) >= 10: break
    return out

def days_ago(rel):
    if not rel: return 999
    rel = rel.lower()
    m = re.search(r"(\d+)\s+(second|minute|hour|day|week|month|year)", rel)
    if not m: return 999
    n = int(m.group(1)); u = m.group(2)
    return {"second": n/86400, "minute": n/1440, "hour": n/24, "day": n, "week": n*7, "month": n*30, "year": n*365}[u]

def to_iso(ds):
    if not ds: return None
    ds = ds.replace("Streamed live on ","").replace("Premiered on ","").replace("Streamed on ","").replace(", "," ")
    for mo,mm in [("Jan","01"),("Feb","02"),("Mar","03"),("Apr","04"),("May","05"),("Jun","06"),("Jul","07"),("Aug","08"),("Sep","09"),("Oct","10"),("Nov","11"),("Dec","12")]:
        ds = ds.replace(f"{mo} ", f"{mm}-")
    for fmt in ("%m-%d %Y", "%m-%d-%Y"):
        try: return datetime.strptime(ds, fmt).strftime("%Y-%m-%d")
        except Exception: pass
    return None

def watch_meta(vid):
    html = fetch(f"https://www.youtube.com/watch?v={vid}")
    d = re.search(r'"dateText":\{"simpleText":"([^"]+)"', html)
    desc = re.search(r'"shortDescription":"(.*?)","isCrawlable"', html)
    chn = re.search(r'"ownerChannelName":"(.*?)"', html)
    return {
        "date_text": d.group(1) if d else "",
        "date": to_iso(d.group(1)) if d else None,
        "desc": (desc.group(1) if desc else "")[:1500].encode().decode("unicode_escape","ignore"),
        "owner": chn.group(1) if chn else "",
        "has_captions": '"captionTracks"' in html,
    }

KW = {
 "AI/Agentic": ["agentic"," ai","artificial intelligence","llm","copilot","ai agent","genai","gen ai"],
 "SD-WAN": ["sd-wan","sdwan","sase","branch","wan"],
 "Campus/Fabric": ["campus","fabric","wi-fi","wifi","access point","cisco live","aruba","mist","extrem","meraki"],
 "Observability/AIOps": ["observability","aiops","telemetry","automation","full stack","digital twin","netops"],
 "NaaS/Platform": ["naas","network as a service","service provider","platform","network cloud"],
 "Security": ["security","soc","zero trust","sse","ztna","firewall","secure"],
 "AI DC": ["ai data center","ai datacenter","silicon one","800g","scale out","ai cluster","infrastructure for ai","ai fabric"],
}
def score(r):
    t = (r["title"] + " " + r.get("desc","")[:300]).lower()
    s = 0
    for k, ws in KW.items():
        if any(w in t for w in ws): s += 2
    d = r.get("days_ago", 99)
    if d <= 1: s += 4
    elif d <= 2: s += 3
    elif d <= 4: s += 2
    elif d <= 7: s += 1
    return s

allv = {}
for name, handle in CHANNELS.items():
    html = fetch(f"https://www.youtube.com/{handle}/videos")
    res = parse_grid(html, name)
    print(f"{name}: {len(res)}")
    for r in res:
        r["days_ago"] = days_ago(r.get("relative",""))
        r["vendor"] = name
        if r["vid"] not in allv:
            allv[r["vid"]] = r
    time.sleep(0.8)

cands = [r for r in allv.values() if r["days_ago"] <= 9]
print("within 9d:", len(cands))
for r in cands: r["score"] = score(r)
cands.sort(key=lambda x: -x["score"])

final = []
for r in cands[:16]:
    m = watch_meta(r["vid"])
    r.update(m)
    r["score"] = score(r)
    final.append(r)
    print(r["score"], r.get("date"), r["days_ago"], "d |", r["vid"], "|", r["owner"][:22], "|", r["title"][:62])

json.dump(final, open(f"{OUT}/ranked2.json","w"), ensure_ascii=False, indent=2)
print("IN-WINDOW:", sum(1 for r in final if r.get("date") and "2026-12-23" <= r["date"] <= "2026-12-30"))
