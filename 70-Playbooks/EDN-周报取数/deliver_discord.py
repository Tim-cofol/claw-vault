#!/usr/bin/env python3
"""Deliver the EDN weekly report to Discord (Feishu app is tenant-side revoked).

Uses pure ASCII attachment filename (Discord strips non-ASCII from names),
keeps `content` under the 2000-char limit, and verifies by reading the
message back + byte-comparing the attachment.
"""
import json
import os
import re
import sys
from pathlib import Path

import requests

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-12-23"
CHANNEL = "1501885611726999752"  # hermes-anounce
OUT = "/root/.hermes/cron/output/edn-insight-data"

tok = None
for line in Path("/root/.hermes/.env").read_text(errors="ignore").splitlines():
    m = re.match(r"^DISCORD_BOT_TOKEN=(.+)$", line.strip())
    if m:
        tok = m.group(1).strip().strip('"').strip("'")
H = {"Authorization": f"Bot {tok}", "User-Agent": "DiscordBot (https://github.com/hermes,1.0)"}

summary = """**EDN 市场洞察周报 2026-12-23（周三）**

🔴 **本周 0 飞书投递**（连续第 3 周）。应用 `cli_a6fc25021df8d013` 租户侧授权失效：fetch / create / append 三条探针全败 20009，tenant token 10014。`lark-cli auth status` 的 `bot: ready` 是假绿灯。**需 owner 在 ruijie.feishu.cn 开放平台确认应用仍安装且已发布，或换新 app_id/app_secret** —— agent 无法代办。本报告改由 Discord 送达，完整报告见附件。

**本周 3 个最关键厂商动作**
1. **Fortinet FortiAgent**（12-17）把 NOC/SOC 调查、根因、变更并入同一工作区，但遥测**只收自家 Fortinet 产品** → agentic ops 底座封闭性坐实
2. **华为 NetMaster 2.0**（12-21）故障自闭环由无线扩到有线+认证；广东移动案例 VIP 投诉 -24.5%、Mobily 定界准确率 60%→90% → 效果数字先到，结算未到
3. **Palo Alto 拟收购 Clutch Security**（12-17）建 Identity Lineage Graph，串联 Agent + 人类委托链 + 机器身份 → agent 正式成为网络策略主体

**对 EDN 最重要的启示**
全行业 85 条证据里，**效果数字满地、效果定价合同零份**——计费全是消耗计量（按 Token、FortiCare 每月 200 万 Token）。同时没有任何一家公布跨厂商设备兼容矩阵。这两件事就是 EDN 的空位：别人在争 agent 功能，**EDN 该争「我管得住哪些设备」+「我能证明什么结果」**。
**本周动作**：① 出《Outcome Meter 规格 v0.1》——把 S4 遥测映射到 3 个可签字业务指标（会议质差率/MTTR/分支可用性），含基线协议与争议处理，本季度可交付，不等 9 月 Mesh；② 发布《EDN 多厂商兼容矩阵 v0.1》——窗口按季度算，新华三灵犀已跨域统一监测（12-18）但未公开兼容矩阵；③ S2 策略模型新增 Agent 维度；④ S1 开放只读 MCP 端点。

📎 完整报告（42,135 字符 / 85 条带链接证据 / 9 节 / 11 家核心厂商）见附件
📁 数据资产 `/root/.hermes/cron/output/edn-insight-data/2026-12-23.json`（138 KB）
📁 原始证据 `.../2026-12-23-partial/`（task-A/B/C.md）
🔗 飞书长住文档 https://ruijie.feishu.cn/docx/Qe1dd7O7XoCAZ9xBeNUc3meLnch （本轮 20009 未写入）"""

assert len(summary) <= 2000, f"summary too long: {len(summary)}"

src = os.path.join(OUT, f"{DAY}-report.md")
att = f"/tmp/EDN-Market-Insight-{DAY}.md"
shutil_copy = Path(src).read_bytes()
Path(att).write_bytes(shutil_copy)

with open(att, "rb") as f:
    r = requests.post(
        f"https://discord.com/api/v10/channels/{CHANNEL}/messages",
        headers=H,
        files={"files[0]": (os.path.basename(att), f, "text/markdown")},
        data={"content": summary},
        timeout=90,
    )
if r.status_code not in (200, 201):
    print("POST FAILED", r.status_code, r.text[:600])
    sys.exit(1)
mid = r.json()["id"]

# verify: message exists + attachment bytes identical
m = requests.get(f"https://discord.com/api/v10/channels/{CHANNEL}/messages/{mid}", headers=H, timeout=60).json()
att_url = (m.get("attachments") or [{}])[0].get("url")
a = requests.get(att_url, headers=H, timeout=90).content
same = a == shutil_copy

out = {
    "channel_id": CHANNEL, "message_id": mid,
    "content_chars": len(summary),
    "attachment_name": (m.get("attachments") or [{}])[0].get("filename"),
    "attachment_bytes_remote": len(a), "attachment_bytes_local": len(shutil_copy),
    "attachment_identical": same,
    "verified": bool(mid) and same and (m.get("attachments") or []) != [],
}
print(json.dumps(out, ensure_ascii=False, indent=2))
Path(f"/tmp/edn-discord-{DAY}.json").write_text(json.dumps(out, ensure_ascii=False))
