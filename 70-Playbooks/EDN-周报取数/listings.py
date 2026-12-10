from pathlib import Path
from urllib.parse import urljoin
from html import unescape
from concurrent.futures import ThreadPoolExecutor
import re,subprocess
base=Path('/tmp/edn-north')
pages={'hw_cn':'https://www.huawei.com/cn/news','hw_en':'https://www.huawei.com/en/news','hwe_cn':'https://e.huawei.com/cn/news','hwe_en':'https://e.huawei.com/en/news','hwcarrier_cn':'https://carrier.huawei.com/cn/news','hwcarrier_en':'https://carrier.huawei.com/en/news','rg_cn':'https://www.ruijie.com.cn/gy/xw/'}
def get(item):
 key,url=item; p=base/(key+'.html'); r=subprocess.run(['curl','-LsS','--max-time','25',url,'-o',str(p),'-w','%{http_code} %{url_effective}'],capture_output=True,text=True); return key,r.stdout
if __name__=='__main__':
 with ThreadPoolExecutor(8) as ex:
  for r in ex.map(get,pages.items()): print(*r)
 for key,url in pages.items():
  p=base/(key+'.html'); print('\n',key, p.stat().st_size if p.exists() else 0)
  seen=set(); n=0
  if not p.exists(): continue
  for a,s in re.findall(r'<a\b([^>]*)>(.*?)</a>',p.read_text(errors='replace'),re.S|re.I):
   m=re.search(r'href=[\x22\x27]([^\x22\x27]+)',a)
   if not m: continue
   href=urljoin(url,unescape(m.group(1))); title=re.sub(r'\s+',' ',unescape(re.sub(r'<[^>]+>',' ',s))).strip()
   if not title or href in seen or not (re.search(r'2026|/news/',href,re.I) and any(w in href for w in ['huawei.com','ruijie.com.cn'])): continue
   print(title,href); seen.add(href); n+=1
   if n>=38: break
