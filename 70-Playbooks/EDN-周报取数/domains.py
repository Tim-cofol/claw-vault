from queries import ThreadPoolExecutor,base
import subprocess
q={
 'd_carrier':('Huawei','carrier.huawei.com','general'), 'd_carrier2':('Huawei intelligent network December 2026','carrier.huawei.com','news'), 'd_net':('Huawei network','huawei.com','general'), 'd_tm':('Huawei Innovate Asia 2026 catalyst autonomous networks','tmforum.org','general'), 'd_ctm':('CTM Macao Huawei enterprise smart city fiber network', 'ctm.net,e.huawei.com,huawei.com','general'), 'd_c114':('华为 新华三 锐捷 智算 网络','c114.com.cn,c114.net','general'), 'd_cww':('华为 新华三 锐捷 智算 网络','cww.net.cn,163.com','general'), 'd_gov':('交换机 防火墙 华为 新华三 锐捷 中标','ccgp.gov.cn,gov.cn','general'), 'd_sd':('SD-WAN 2026年12月 中标 网络 网络安全 广域网','chinabidding.org.cn,ccgp.gov.cn,10086.cn,chinatelecom.com.cn,chinaunicom.com.cn','general'), 'd_sd2':('SD-WAN 安全 专线 采购 中标 12月 广域网','ccgp.gov.cn,gov.cn,chinabidding.cn,chinabidding.com','general'), 'd_h3c':('新华三','h3c.com','general'), 'd_h3c2':('新华三 Cloudnet 智算 网络 智能体','h3c.com,qq.com','general'), 'd_edn':('锐捷 EDN 体验驱动网络','ruijie.com.cn','general'), 'd_cancun':('Huawei Cloud LatAm Spark Cancun December 2026 partner infrastructure','huawei.com,huaweicloud.com,prnewswire.com','general'), 'd_gitex':('Huawei GITEX December 2026 campus resilience agreement partnership enterprise Dubai','huawei.com,gitex.com,wam.ae','general'), 'd_tech':('新华三 华为 数据中心 交换机 2026年12月','ithome.com,51cto.com,cloud.tencent.com,ctocio.com.cn','general'), 'd_h3c_case':('新华三 园区 数据中心 安全 网络 中标','h3c.com','general'), 'd_merchant':('Huawei Telco December 2026 deployment autonomous network network operator enterprise','developingtelecoms.com,rcrwireless.com,lightreading.com,telecomreview.com','news'), 'd_h3c_mkt':('新华三 山东人工智能产业生态峰会 济南 12月 2026 新华三'), 'd_award':('2026年中国通信学会科学技术奖 网络 华为 新华三 锐捷')}
def go(pair):
 n,x=pair
 x=(x,None,'news') if isinstance(x,str) else x
 s,d,t=x
 a=['/root/.local/bin/tvly','search',s,'--time-range','week','--topic',t,'--max-results','15','--json','-o',str(base/'raw'/f'{n}.json')]
 if d: a+=['--include-domains',d]
 try:
  r=subprocess.run(a,capture_output=True,text=True,timeout=55); print(n,r.returncode,r.stderr.strip()[:200],flush=True)
 except Exception as e: print(n,e,flush=True)
with ThreadPoolExecutor(7) as ex: list(ex.map(go,q.items()))
