from concurrent.futures import ThreadPoolExecutor
import json,re,urllib.request,sys
from pathlib import Path
ids='hjg5feHZZCA zr4SW6Ugnug q9xMxEWgToQ 42TDcGZ1JO4 sQTXnDQy3ys jeViJiFucYk V-jJyiCgMRE JfuyULNxtxs dlRTXTPFIvk U4DqRjhXkys'.split()
def get(i):
 u=f'https://www.youtube.com/watch?v={i}'
 try:
  r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36','Cookie':'CONSENT=YES+cb'}); t=urllib.request.urlopen(r,timeout=12).read().decode()
  fields={k:re.findall(p,t)[:2] for k,p in {'dateText':r'"dateText":\{"simpleText":"([^"]+)', 'relative':r'"relativeDateText":\{"simpleText":"([^"]+)', 'owner':r'"ownerChannelName":"([^"]+)', 'title':r'<meta name="title" content="([^"]+)"'}.items()}; return {'vid':i,'url':u,**fields}
 except Exception as e: return {'vid':i,'url':u,'error':str(e)}
with ThreadPoolExecutor(max_workers=6) as e: data=list(e.map(get,ids))
Path('/tmp/edn-east/c_yt_metadata.json').write_text(json.dumps(data,indent=2)); print(json.dumps(data,indent=2))
