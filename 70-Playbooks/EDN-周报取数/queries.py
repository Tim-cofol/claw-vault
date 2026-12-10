from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
base=Path('/tmp/edn-north')
queries={
'hw_corp':'华为 企业业务 政企 网络 2026年12月 华为 新闻 site:huawei.com',
'hw_en':'Huawei enterprise network December 2026 launch site:huawei.com',
'hw_sd':'华为 SD-WAN SD-Branch 云广域网 安全融合 招标 中标',
'hw_campus':'华为 星河AI 园区网 CloudCampus Wi-Fi iMaster NCE 发布 2026年12月',
'hw_datacom':'华为 数据通信 星河AI 网络 数据中心 交换机 2026 12月',
'hw_e':'华为 企业业务 园区 数据中心 广域网 项目 site:e.huawei.com',
'hw_e_en':'Huawei Enterprise Xinghe AI Network campus data center WAN iMaster NCE site:e.huawei.com',
'hw_carrier':'华为 运营商 自智网络 智能体 IP 承载 广域网 site:carrier.huawei.com',
'hw_agents':'华为 网络智能体 NetOps AIOps 网络 智能运维 自智网络 2026年12月',
'hw_sec':'华为 安全 SD-WAN SASE 园区 防火墙 项目 政企 金融 12月',
'hw_case':'华为 园区网 数据中心 网络 中标 运营商 银行 政企 12月 2026',
'h3c_cn':'新华三 网络 新闻 2026年12月 site:h3c.com/cn',
'h3c_en':'H3C networking data center campus AIOps December 2026 site:h3c.com/en',
'h3c_network':'新华三 H3C 新品 网络 Wi-Fi 交换机 园区 广域网 2026年12月',
'h3c_ops':'新华三 智能运维 网络 智能体 AIOps NetOps AD-NET 2026年12月',
'h3c_sd':'新华三 H3C SD-WAN 安全融合 SASE 招标 中标 运营商 政企 金融 12月',
'h3c_dc':'新华三 数据中心 网络 交换机 AI 算力 集群 12月 2026',
'h3c_case':'新华三 中标 园区网 数据中心 交换机 银行 政企 运营商 2026年12月',
'rg':'锐捷 网络 EDN SD-WAN 智能运维 园区网 2026年12月 发布 中标',
'rg_primary':'锐捷 网络 云桌面 SD-WAN 智能运维 数据中心 园区网 site:ruijie.com.cn 2026年12月',
'c114':'华为 新华三 锐捷 网络 2026 12月 site:c114.com.cn',
'cww':'华为 新华三 锐捷 网络 运维 2026 12月 site:cww.net.cn',
'it':'华为 新华三 锐捷 网络 2026 12月 site:ithome.com',
'51ct':'华为 新华三 锐捷 企业网络 2026年12月 site:51cto.com',
'wx':'华为 企业业务 新华三 网络 2026 12月 site:mp.weixin.qq.com',
'netops':'华为 新华三 锐捷 网络智能体 运营商 自智网络 12月',
'bid':'SD-WAN 广域网 安全融合 中标 华为 新华三 锐捷 2026年12月',
'hw_short':'Huawei Xinghe AI network announcement',
'h3c_short':'新华三 新华三集团 紫光股份',
}
def query(item):
 name,q=item
 topic='general' if name in ('hw_e','h3c_cn','wx','hw_case','h3c_case','bid','rg_primary') else 'news'
 cmd=['/root/.local/bin/tvly','search',q,'--time-range','week','--topic',topic,'--max-results','15','--json','-o',str(base/'raw'/f'{name}.json')]
 try:
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=55); print(name,r.returncode,r.stderr.strip()[:250],flush=True)
 except Exception as e: print(name,e,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(7) as ex: list(ex.map(query,queries.items()))
