from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys,json
base=Path('/tmp/edn-east')
news={
'fortinews':'site:fortinet.com Fortinet FortiSASE FortiOS FortiGuard December 2026 newsroom blog release',
'fortipro':'Fortinet December 2026 FortiSASE Secure SD-WAN FortiOS release FortiGuard advisory',
'zscaler':'Zscaler ZIA ZPA Zero Trust SSE Zscaler December 2026 newsroom blog release',
'zsnews':'site:zscaler.com Zscaler December 2026 Zero Trust AI agentic ZIA ZPA',
'panw':'Palo Alto Networks December 2026 Prisma SASE Cortex XSIAM Strata Network Security AI earnings product',
'panwnews':'site:paloaltonetworks.com Palo Alto Networks December 2026 news Prisma SASE Cortex XSIAM Strata CyberArk December 2026',
'nilesite':'site:nilesecure.com Nile Networks security campus networking NaaS December 2026',
'nileexact':'"Nile Networks security" "Nile Secure" network as a service enterprise December 2026',
'nileanalyst':'"Nile Secure" campus network as a service customer analyst partner deployment December 2026',
'agentic':'agentic network operations NetOps AI agents network automation December 2026 Cisco HPE Juniper Arista Nokia',
'aiops':'AIOps network assurance IT operations network observability product launch news December 2026',
'naas':'network as a service NaaS enterprise campus networking partners December 2026',
'whitebox':'white box Ethernet network switches SONiC Open Compute Project December 2026 networking',
'ieee':'IEEE 802.3 Ethernet task force 800G 1.6T 3.2T December 2026 IEEE Ethernet Alliance',
'silicon':'Broadcom Nvidia Cisco Marvell Ethernet switching silicon networking chip December 2026 announcement',
'sase':'SASE SSE security service edge SD-WAN enterprise cloud security December 2026 announcement',
'zerotrust':'Zero Trust network access ZTNA identity segmentation policy December 2026 enterprise release',
'obs':'network observability telemetry OpenTelemetry digital experience monitoring December 2026',
'dexdem':'digital employee experience Dex DEM digital experience monitoring Nexthink ControlUp Riverbed ThousandEyes December 2026',
'digitaltwin':'network digital twin network simulation campus networking December 2026 news',
'fabric':'campus fabric wired wireless EVPN VXLAN enterprise network December 2026',
'nac':'network access control NAC identity Cisco Aruba Fortinet Forescout December 2026',
'policy':'network security policy orchestration automation Tufin AlgoSec FireMon December 2026',
'analyst':'enterprise networking December 2026 Agentic Ops NaaS SASE Network World SDxCentral Packet Pushers Forrester Gartner IDC',
}
yt={k:v+' youtube video' for k,v in dict(cisco='Cisco enterprise networking',aruba='HPE Aruba Networking Central',mist='Juniper Mist AI campus',arista='Arista Networks CloudVision',huawei='Huawei Enterprise networking',h3c='H3C enterprise networking',extreme='Extreme Networks enterprise networking',fortinet='Fortinet FortiSASE',zscaler='Zscaler Zero Trust',panw='Palo Alto Networks Prisma SASE',nile='Nile Secure NaaS enterprise networking',ciscolive='Cisco Live networking',atmosphere='Aruba Atmosphere networking',beyond='Juniper Beyond networking',ace='Arista ACE networking',accelerate='Fortinet Accelerate',zenith='Zscaler ZenithLive',ignite='Palo Alto Ignite',gartner='Gartner enterprise networking analyst',forrester='Forrester enterprise networking analyst',idc='IDC enterprise networking analyst').items()}
extra=base/(sys.argv[1] if len(sys.argv)>1 and sys.argv[1].endswith('.json') else 'extra.json')
if len(sys.argv)>1: items=[(f'c_{k}',v,False) for k,v in json.loads(extra.read_text()).items()]
else: items=[(f'c_{k}',v,False) for k,v in news.items()]+[(f'c_yt_{k}',v,True) for k,v in yt.items()]
def run(it):
 k,q,y=it; f=base/'raw'/f'{k}.json'; cmd=['/root/.local/bin/tvly','search',q,'--time-range','week']+(['--include-domains','youtube.com','--max-results','6'] if y else ['--topic','news','--max-results','15'])+['--json','-o',str(f)]
 try:
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=45)
  print(k,r.returncode,len(json.loads(f.read_text()).get('results',[])) if f.exists() else 0,(r.stderr or r.stdout).strip()[:200],flush=True)
 except Exception as e: print(k,str(e),flush=True)
with ThreadPoolExecutor(max_workers=6) as ex: list(ex.map(run,items))
