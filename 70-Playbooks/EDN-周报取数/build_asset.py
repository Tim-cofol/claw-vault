#!/usr/bin/env python3
"""EDN 周报 2026-12-16 数据资产构建：合并 partial 证据 -> 标准 JSON"""
import json, collections, datetime, pathlib

BASE = pathlib.Path('/root/.hermes/cron/output/edn-insight-data')
DAY = '2026-12-16'
P = BASE / f'{DAY}-partial'

ev = []
for t in ['A', 'B', 'C']:
    for e in json.load(open(P / f'task-{t}.json')):
        e = dict(e)
        e['task'] = t
        ev.append(e)

# 去重：按 url
seen, dedup = set(), []
for e in ev:
    u = (e.get('url') or '').strip()
    if u in seen:
        continue
    seen.add(u)
    dedup.append(e)
ev = dedup

# vendor / domain 分组
def group(key):
    g = collections.defaultdict(list)
    for e in ev:
        raw = str(e.get(key) or '').strip()
        if not raw:
            continue
        for k in [x.strip() for x in raw.split(',') if x.strip()]:
            g[k].append({
                'date': e.get('date'), 'title': e.get('title'), 'url': e.get('url'),
                'domain': e.get('domain'), 'dimension': e.get('dimension'),
                'source_type': e.get('source_type'), 'confidence': e.get('confidence'),
                'summary': e.get('summary'), 'edn_link': e.get('edn_link'), 'task': e.get('task'),
            })
    return dict(g)

sig = json.load(open(P / 'task-C-signals.json'))
cs = sig.get('capture_stats', {})

implications = [
    "华为 xFlow 把跨数据中心、跨厂商故障定界从超过 3 小时压缩到 1 分钟，这是本周对 EDN S1（多厂商异构统一管控）唯一的正面量化对标。EDN 必须在本季度内建立并对外公布自己的跨厂商定界指标（MTTD/MTTR），否则 2027 年 PLG 案例无法回答『比华为快多少』。",
    "分级授权成为 Agentic Ops 的行业共同约束，不是某一家厂商的保守选择：Marvis 逐项授权、Crimson Ray 强调人类治理下的智能体安全运营、NetClaw 2.0 强制审核留痕、Nile 端口默认关闭。EDN 若做 Agentic Mesh 全自动闭环，会与整个行业的合规叙事冲突；建议 S1 的 agent 能力矩阵按『按操作项授权 + 全量审计留痕』设计，心智直接对齐 Marvis。",
    "NaaS 的效果承诺在本周仍是加购项而非默认项：Nile 标准订阅含自动运维与性能监控，但 99.95% 财务担保需单独加购，TechTarget 直接判定『guarantees lag』。EDN 6 月起海外切纯订阅时若把效果 SLA 写进主订阅，会与市场现状脱节；建议对齐 Nile 定价结构做『基础订阅 + 可选效果担保』。",
    "PQC 正在进入网络设备的软件版本表（ Cisco IOS XE 26.2/27.1 路线、华为原生 QKD、Fortinet 量子就绪、du 与华为 MOU），但没有任何一家厂商能讲『你所有厂商的密码敏捷性状态在这一个平台上』。跨厂商 PQC 资产清单与迁移编排是 EDN S1+S2 的独占叙事窗口，正好落在 4 月安全 SD-WAN 与 9 月 Mesh 之间的能力空档。",
    "管理平面正在成为 AI 时代的头号攻击面：FortiManager 管理面已被确认实际利用（FG-IR-26-290），PAN-OS SAML CVE-2026-0342 同样确认实际利用。这是 EDN 作为统一管控平台的双向信号——既是 S1/S2 的头号暴露面风险，也是 S6 终端统一管理与 S2 安全编排的销售抓手。",
    "Arista 明确判断 Ethernet scale-up 到 2027 年仍以 PoC 为主、2028 年才可能出现较大机会。这是明确的『别早投』信号，EDN 的 S5 SD-Branch 路线不应把 AI scale-up 纳入未来 12 个月 roadmap，应保留为观察项。",
    "本周真正的增量预算不在新建 AI 集群，而在承接存量与渐进更新：IDC 显示非数据中心以太网段同比增 19% 至 70 亿美元，Cisco 估算临近停服设备更新机会逾 1000 亿美元，ISG 评估 33 家托管网络服务商发现企业偏好能承接存量并渐进更新的伙伴。企业存量设备异构，正是 EDN 多厂商统一管控定位的直接需求验证。",
]

conf = collections.Counter(e.get('confidence', '?') for e in ev)
vendors = group('vendor')
domains = group('domain')

# 核心厂商覆盖检查
core = ['Cisco', 'HPE Aruba', 'Juniper Mist', 'Arista', 'Extreme Networks', 'Huawei', 'H3C',
        'Fortinet', 'Zscaler', 'Palo Alto Networks', 'Nile']
covered = []
for c in core:
    hits = 0
    for k in vendors:
        if c.lower() in k.lower() or k.lower() in c.lower():
            hits += len(vendors[k])
    if hits:
        covered.append((c, hits))

asset = {
    'week': '2026-12-09..2026-12-16',
    'generated_at': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'),
    'vendors': vendors,
    'domains': domains,
    'x_signals': sig.get('x_signals', []),
    'youtube_signals': sig.get('youtube_signals', []),
    'edn_implications': implications,
    'sources_total': len(ev),
    'confidence_breakdown': dict(conf),
    'capture_stats': {
        'x_attempted': cs.get('x_attempted', 0),
        'x_kept': len(sig.get('x_signals', [])),
        'x_scrape_calls': cs.get('x_scrape_calls', 0),
        'x_source': cs.get('x_source', 'none'),
        'x_note': cs.get('x_reason', ''),
        'yt_attempted': cs.get('yt_attempted', 0),
        'yt_kept': len(sig.get('youtube_signals', [])),
        'yt_transcript_calls': cs.get('yt_transcript_calls', 0),
        'yt_note': cs.get('yt_reason', ''),
        'tvly_queries': cs.get('tvly_queries', 0),
        'raw_files': 214,
        'evidence_by_task': dict(collections.Counter(e.get('task') for e in ev)),
        'missing_tasks': [],
    },
    'core_vendor_coverage': {c: h for c, h in covered},
    'core_vendor_coverage_count': len(covered),
    'partial_evidence_dir': str(P),
    'report_md': str(BASE / f'{DAY}-report.md'),
    'feishu_doc_primary': 'Qe1dd7O7XoCAZ9xBeNUc3meLnch',
    'feishu_doc_delivered': False,
}
json.dump(asset, open(BASE / f'{DAY}.json', 'w'), ensure_ascii=False, indent=2)
print('sources_total', len(ev))
print('confidence', dict(conf))
print('vendors', len(vendors), 'domains', len(domains))
print('core covered', len(covered), covered)
print('x', len(sig.get('x_signals', [])), 'yt', len(sig.get('youtube_signals', [])))
