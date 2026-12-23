#!/usr/bin/env python3
"""Finalize the EDN data-asset JSON: implications + delivery status."""
import datetime
import json
import os
import sys

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-12-23"
OUT = "/root/.hermes/cron/output/edn-insight-data"
p = os.path.join(OUT, f"{DAY}.json")
a = json.load(open(p, encoding="utf-8"))

a["edn_implications"] = [
    {"id": "IMP-1", "module": "S1+S2", "confidence": "H1",
     "finding": "Agentic Ops 控制范式已收敛为「agent 提议→策略内自动执行→人工审批」，但全部玩家底座都是自家设备（FortiAgent 明说只收 Fortinet 遥测；H3C 灵犀、HPE Marvis 均未公开跨厂商设备兼容清单）。",
     "action": "起草并对外发布《EDN 多厂商兼容矩阵 v0.1》，覆盖 S1/S5 主力型号。这是本周市场上无人占据的护城河。"},
    {"id": "IMP-2", "module": "S4+PLG", "confidence": "H1",
     "finding": "全行业都在出效果数字（华为 VIP 投诉 -24.5%、故障定界 90%、一跳闭环 87%；Fortinet Finvivir 安全成本 -40%；H3C 灵犀告警压缩 90%），但计费全部是资源消耗计量（按 Token 结算、FortiCare 每月 200 万 Token），85 条证据中零份可核验的效果定价合同。",
     "action": "产出《Outcome Meter 规格 v0.1》：把 S4 遥测映射到 3 个可签字业务指标（会议质差率 / MTTR / 分支可用性），含基线协议、复算方法、争议处理流程。本季度可交付规格，不需等 9 月 Mesh。"},
    {"id": "IMP-3", "module": "S3", "confidence": "H1",
     "finding": "Agent 已成为网络策略主体：Cisco 12-22 路线要做 agent gateway（服务端注入凭据、按单个 agent 动作评估策略）；Palo Alto 12-17 收购 Clutch Security 建 Identity Lineage Graph（Agent + 人类委托链 + 机器身份）。",
     "action": "在 S2 策略对象模型新增 Agent（agent_id / 委托链 / 动作集 / 凭据注入），与 User/Device 并列。模型变更，非新功能。"},
    {"id": "IMP-4", "module": "S1", "confidence": "H1",
     "finding": "MCP 已成为控制面标准接口（Equinix Fabric MCP 12-17、Cisco 多 MCP 参考 12-19、CurrentWare 只读 MCP Connector 12-16），写操作分级授权 + 全量留痕成为共识。",
     "action": "S1 统一管控 API 开放只读 MCP 端点，全程记录调用方与请求，写操作默认拒绝。"},
    {"id": "IMP-5", "module": "S1+S4", "confidence": "H1",
     "finding": "Cisco 把《你的眼睛会骗你》写进 MSP 运维参考标题，承认「设备侧状态」与「路径侧实况」是两个互相矛盾的事实平面；多数厂商的 agentic ops 只跑在一个平面。",
     "action": "把 S1（多厂商设备状态）+ S4（路径与体验）做成「双事实平面」联合视图并命名为独立 SKU——竞对难以抄，因为 EDN 设备侧本就跨厂商。"},
    {"id": "IMP-6", "module": "市场结构", "confidence": "H1",
     "finding": "园区是市场的慢半边：Gartner 4Q26 公开摘要判断 AI 推动数据中心交换增长加快、园区交换增长放缓；Arista 12-18 单周 +19.3% 至 226.20 美元；ST×AWS 签多年数十亿美元 InP 激光协议。钱在 AI 侧。",
     "action": "不追 AI fabric 规模（Broadcom/Arista/NVIDIA 地盘），去打「AI fabric 之上的跨厂商保障与受控自治层」。"},
    {"id": "IMP-7", "module": "GTM", "confidence": "H1",
     "finding": "Microsoft 12-18 复盘 12-13/14 故障：一次已通过审批的内部安全扫描仍致多区域二十余项服务中断，修复为「后续扫描分阶段推行」+ 止损回滚。审批本身不是安全机制。",
     "action": "把「多厂商变更的灰度 / 止损 / 回滚留痕」作为 EDN 卖 agentic 自治能力的核心客户侧证据；同时约束 EDN 自身 S1 自动化不得跳过灰度。"},
    {"id": "IMP-8", "module": "竞争", "confidence": "H1",
     "finding": "新华三灵犀（12-18）已在做跨网络/服务器/存储/安全设备/云平台统一监测 + 多智能体调度 + 90% 告警压缩口径，是 EDN S1+S2 在国内最直接的功能对标，且未公开跨厂商设备兼容矩阵与 GA 日期。",
     "action": "把窗口期当季度级紧迫度处理：兼容矩阵与 Outcome Meter 两项须在 H3C 补上矩阵之前落地。"},
    {"id": "IMP-9", "module": "GTM", "confidence": "H1",
     "finding": "新华三成都政务云（12-18）以「联合运营 + 统一 SLA + 可用性台账」服务 41 家市级单位 / 21 区县 / 847 系统 / 99.99% 可用率，自 2018 年持续运营。",
     "action": "设计 EDN 的「联合运营 + 可用性台账」服务形态与报价，而非只卖 license；至少 1 个政企机会点采用该形态。"},
    {"id": "IMP-10", "module": "海外订阅", "confidence": "H1/H2",
     "finding": "订阅化已是主流：Extreme Platform ONE 占订阅订单逾半（Zacks 12-22，H2），并出现银行用其运营整个分支网络；但按效果付费仍无落地。",
     "action": "海外纯订阅线与「消耗计量→效果计价」阶梯并行：先把 Outcome Meter 接进计费系统，使订阅具备按效果分档能力。"},
]

report = os.path.join(OUT, f"{DAY}-report.md")
a["report_md"] = report
a["report_chars"] = len(open(report, encoding="utf-8").read())

a["delivery_status"] = os.environ.get("EDN_DELIVERY_STATUS", "partial")
a["delivery_error"] = (
    "Feishu app cli_a6fc25021df8d013 lost tenant-side authorization (3rd consecutive week). "
    "Probes 2026-12-23 08:47-09:04 CST: lark-cli docs +fetch --as bot -> 20009 \"The specified app is not installed\"; "
    "lark-cli docs +create --as bot -> 20009 (bot fallback path also dead); "
    "lark-cli docs +update --command append --as bot (real Step-4 op) -> 20009; "
    "POST /open-apis/auth/v3/tenant_access_token/internal -> 10014 \"app unauthorized\". "
    "lark-cli auth status still reports bot:ready = FALSE GREEN (only proves a local secret exists, not that the app can mint a tenant token). "
    "First 10014 in gateway.log was 2026-12-02 09:14. Owner action required: in ruijie.feishu.cn Open Platform confirm app "
    "cli_a6fc25021df8d013 is still installed AND published, or supply new app_id/app_secret -> update ~/.hermes/.env -> "
    "lark-cli config init -> restart gateway. `lark-cli auth login` (device flow) cannot be done by the agent either."
)
a["feishu_doc_delivered"] = False
a["feishu_doc_delivered_via"] = "discord"
fb = os.environ.get("EDN_FALLBACK_JSON", "")
a["delivery_fallback"] = json.loads(fb) if fb else None
a["delivery_verified_at"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
a["capture_stats"]["capture_stats_note"] = (
    "SupaData returned HTTP 429 limit-exceeded on the very first scrape -> ALL SupaData tools disabled for the round "
    "(0 supadata calls). Everything (official pages, YouTube watch pages, X posts) via web_extract. "
    "YouTube captions came from watch-page embedded captions, not native transcripts - signal-quality ceiling for the round. "
    "X: 2 single posts kept, 3 URL requests; metrics null (web_extract cannot get like/retweet/reply breakdowns)."
)
a["capture_stats"]["tvly_queries"] = 83 + 59 + 154
a["capture_stats"]["raw_files"] = 83 + 59 + 149
a["capture_stats"]["web_extract_calls"] = 22

json.dump(a, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({
    "out": p, "sources_total": a["sources_total"], "unique_urls": a["unique_urls"],
    "implications": len(a["edn_implications"]), "report_chars": a["report_chars"],
    "delivery_status": a["delivery_status"], "bytes": os.path.getsize(p),
}, ensure_ascii=False, indent=2))
