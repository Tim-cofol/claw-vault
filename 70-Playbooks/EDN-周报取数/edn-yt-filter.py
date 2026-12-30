#!/usr/bin/env python3
import json, re, subprocess, sys
from datetime import datetime, timezone, timedelta

OUT = "/root/.hermes/cache/scratch/edn-yt-20261230"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
C = json.load(open(f"{OUT}/candidates.json"))

def days_ago(rel):
    if not rel: return 999
    rel = rel.lower()
    m = re.search(r"(\d+)\s+(second|minute|hour|day|week|month|year)", rel)
    if not m: return 999
    n = int(m.group(1)); u = m.group(2)
    return {"second": n/86400, "minute": n/1440, "hour": n/24, "day": n, "week": n*7, "month": n*30, "year": n*365}[u]

# filter: within last 8 days + has real views/title
cands = []
for vid, r in C.items():
    d = days_ago(r.get("relative",""))
    if d > 8: continue
    if len(r.get("title","")) < 12: continue
    r["days_ago"] = round(d,2)
    cands.append(r)

# relevance keywords for EDN
KW = {
 "AI/Agentic": ["agentic","ai "," ai","artificial intelligence","llm","copilot","agent"],
 "SD-WAN": ["sd-wan","sdwan","sase","branch","wan"],
 "Campus/Fabric": ["campus","fabric","wi-fi","wifi","access point","cisco live","aruba","mist","extrem"],
 "Observability/AIOps": ["observability","aiops","a i ops","telemetry","automation","full stack","digital twin"],
 "NaaS/Platform": ["naas","network as a service","service provider","platform"],
 "Security": ["security","soc","zero trust","sse","ztna","firewall"],
 "AI DC": ["ai data center","ai datacenter","silicon one","800g","scale out","ai cluster","infrastructure for ai"],
}
def score(r):
    t = r["title"].lower() + " " + r.get("qtext","").lower()
    s = 0
    for k, ws in KW.items():
        if any(w in t for w in ws): s += 2
    if r["days_ago"] <= 1: s += 3
    elif r["days_ago"] <= 3: s += 2
    elif r["days_ago"] <= 5: s += 1
    # prefer official vendor channels
    ch = r.get("channel","").lower()
    if any(k in ch for k in ["cisco","aruba","juniper","mist","arista","huawei","h3c","extreme","fortinet","zscaler","palo alto","nile","gartner","forrester","idc"]): s += 3
    r["score"] = s
    return s

for r in cands: score(r)
cands.sort(key=lambda x: -x["score"])

# exact dateText for top 20
def fetch_html(url):
    r = subprocess.run(["curl","-sSL","--max-time","40","-H","Cookie: CONSENT=YES+cb","-H",f"User-Agent: {UA}",url],
                       capture_output=True, text=True, errors="ignore")
    return r.stdout

def to_iso(ds):
    if not ds: return None
    ds = ds.replace("Streamed live on ","").replace("Premiered on ","").replace("Streamed on ","")
    for mo,mm in [("Jan","01"),("Feb","02"),("Mar","03"),("Apr","04"),("May","05"),("Jun","06"),("Jul","07"),("Aug","08"),("Sep","09"),("Oct","10"),("Nov","11"),("Dec","12")]:
        ds = ds.replace(f"{mo} ", f"{mm}-")
    try:
        return datetime.strptime(ds, "%m-%d, %Y").strftime("%Y-%m-%d")
    except Exception:
        try: return datetime.strptime(ds, "%m-%d %Y").strftime("%Y-%m-%d")
        except Exception: return None

final = []
for r in cands[:22]:
    html = fetch_html(f"https://www.youtube.com/watch?v={r['vid']}")
    d = re.search(r'"dateText":\{"simpleText":"([^"]+)"', html)
    desc = re.search(r'"shortDescription":"(.*?)","isCrawlable"', html)
    chn = re.search(r'"ownerChannelName":"(.*?)"', html) or re.search(r'"author":"(.*?)"', html)
    r["date_text"] = d.group(1) if d else ""
    r["date"] = to_iso(r["date_text"]) or ""
    r["desc_raw"] = (desc.group(1) if desc else "")[:1200]
    r["owner"] = chn.group(1) if chn else r.get("channel","")
    final.append(r)
    print(r["score"], r["date"] or "?", r["days_ago"], "d |", r["vid"], "|", r["title"][:70], "|", r.get("owner","")[:25])

json.dump(final, open(f"{OUT}/ranked.json","w"), ensure_ascii=False, indent=2)
print("\nIN-WINDOW:", sum(1 for r in final if r["date"] and "2026-12-24" <= r["date"] <= "2026-12-30"))
