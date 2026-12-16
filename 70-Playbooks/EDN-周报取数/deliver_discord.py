#!/usr/bin/env python3
"""EDN 周报 2026-12-16 交付：Discord 唯一可用通道（飞书凭证租户侧失效）"""
import json, re, pathlib, requests

REPORT = pathlib.Path('/root/.hermes/cron/output/edn-insight-data/2026-12-16-report.md')
ATTACH = pathlib.Path('/tmp/edn-week/EDN-Market-Insight-2026-12-16.md')
ATTACH.write_bytes(REPORT.read_bytes())

tok = re.search(r'^DISCORD_BOT_TOKEN=(.+)$',
                pathlib.Path('/root/.hermes/.env').read_text(errors='ignore'), re.M).group(1).strip().strip('"').strip("'")
CH = '1501885611726999752'   # hermes-anounce

SUMMARY = """**EDN 市场洞察周报 2026-12-16**（覆盖 12-09~12-16）｜80 条证据｜11/11 核心厂商｜H1=55
**本周 3 个关键信号**
1. **华为 xFlow 给出「跨厂商统一定界」的第一个量化对标值**：跨 DC、跨厂商故障定界从 >3 小时压到 1 分钟（H1）。这是本周对 EDN S1 唯一的正面竞争坐标 —— EDN 必须本季度内拿到自己的跨厂商 MTTD/MTTR 数字。
2. **Agentic Ops 的行业共识是「分级授权 + 审计留痕」，不是全自动**：Marvis 逐项授权、Crimson Ray 定位「人工治理下的智能体安全运营」、NetClaw 2.0 强制审核留痕、Nile 端口默认关闭 —— 四条独立路径撞到同一堵墙。EDN 做 Agentic Mesh 若押全自动会孤立。
3. **增量预算在「承接存量 + 渐进更新」，不在新建 AI 集群**：IDC 非数据中心以太网段 +19% 至 70 亿美元；Cisco 估算临近停服设备更新机会逾 1,000 亿美元；ISG 发现企业偏好能承接存量的托管伙伴。企业存量异构 = EDN 基本盘。

**对 EDN 最重要的启示**
> 跨厂商治理层是本周唯一确认的市场空白：跨厂商 PQC 状态 + agent 审计回放 + 管理面健康度 + NHI 身份治理，每家在自家内都能做，但**只有不拥有硬件的平台能做跨厂商版** —— 而华为/Cisco/HPE/新华三都在往「统一自家」走，不会主动做。这正好落在 EDN S1 数据平台 + S2 策略编排的组合上，且 4 月安全 SD-WAN 与 9 月 Mesh 之间有空档。建议本季度三件事：① 建跨厂商定界基线；② agent 治理面写成设计约束不是功能需求；③ S1 数据平台加 PQC/管理面/审计三类 schema。

**本轮唯一的跨厂商独占叙事窗口**：PQC 正在进入设备软件版本表（Cisco IOS XE 26.2/27.1、华为原生 QKD、Fortinet 量子就绪），但每家只能讲自己家 —— 「你所有厂商的密码敏捷性状态在这一个平台上」目前无人占位。

🔴 **本周 0 飞书投递**：应用 cli_a6fc25021df8d013 租户侧失效（20009/10014，bot 与 fallback 路径均不可用，首次 2026-12-02），已改由 Discord 投递本报告全文附件。待办：开放平台确认该应用仍安装且已发布，或提供新 app_id/secret。
📄 完整报告见附件｜数据资产：/root/.hermes/cron/output/edn-insight-data/2026-12-16.json"""

assert len(SUMMARY) < 2000, f'summary too long: {len(SUMMARY)}'

H = {'Authorization': f'Bot {tok}', 'User-Agent': 'DiscordBot (https://github.com/hermes,1.0)'}
with open(ATTACH, 'rb') as f:
    r = requests.post(f'https://discord.com/api/v10/channels/{CH}/messages', headers=H,
                      files={'files[0]': (ATTACH.name, f, 'text/markdown')},
                      data={'content': SUMMARY}, timeout=90)
print('POST status', r.status_code)
mid = r.json().get('id')
if not mid:
    print(r.text[:800]); raise SystemExit(1)

# 回读验证：消息 id + 附件字节与本地一致
m = requests.get(f'https://discord.com/api/v10/channels/{CH}/messages/{mid}', headers=H, timeout=60).json()
att = m.get('attachments', [])
a = requests.get(att[0]['url'], headers=H, timeout=60).content
local = REPORT.read_bytes()
ok_bytes = (a == local)
print(json.dumps({
    'message_id': mid,
    'channel_id': CH,
    'content_len': len(m.get('content') or ''),
    'attach_name': att[0].get('filename'),
    'attach_size': att[0].get('size'),
    'local_size': len(local),
    'bytes_match': ok_bytes,
    'verified': bool(mid) and ok_bytes and len(m.get('content') or '') > 500,
}, ensure_ascii=False, indent=2))

json.dump({
    'channel': 'discord', 'channel_id': CH, 'channel_name': 'hermes-anounce',
    'message_id': mid, 'method': 'Discord REST API POST multipart (content + markdown attachment)',
    'attached_file': ATTACH.name, 'attached_size': len(local),
    'verified': ok_bytes,
    'verification_method': 'GET /channels/{id}/messages/{mid} -> id match + content_len ' + str(len(m.get('content') or '')) + ' + attachment byte-compare',
    'delivered_at': '2026-12-16T08:5x CST',
}, open('/tmp/edn-week/discord_delivery.json', 'w'), ensure_ascii=False, indent=2)
