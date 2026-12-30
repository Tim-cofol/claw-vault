#!/usr/bin/env python3
"""EDN 2026-12-30 Discord fallback delivery (Feishu app tenant-revoked: 20009 + 10014)."""
import json, os, re, sys
from pathlib import Path
import requests

DAY = "2026-12-30"
CHANNEL = "1501885611726999752"  # hermes-anounce
OUT = "/root/.hermes/cron/output/edn-insight-data"

tok = None
for line in Path("/root/.hermes/.env").read_text(errors="ignore").splitlines():
    m = re.match(r"^DISCORD_BOT_TOKEN=(.+)$", line.strip())
    if m:
        tok = m.group(1).strip().strip('"').strip("'")
H = {"Authorization": f"Bot {tok}", "User-Agent": "DiscordBot (https://github.com/hermes,1.0)"}

summary = """**EDN 市场洞察周报 2026-12-30（周三）**

🔴 **本周 0 飞书投递**（连续第 4 周：12-09/16/23/30）。应用 `cli_a6fc25021df8d013` 租户侧授权失效：append 写入 → `20009 The specified app is not installed`，tenant token → `10014 app unauthorized`。`lark-cli auth status` 的 `bot: ready` 是**假绿灯**（只证明本地有 secret）。**需 owner 在 ruijie.feishu.cn 开放平台确认应用仍安装且已发布，或换新 app_id/app_secret** —— agent 无法代办。本报告改由 Discord 送达，完整报告见附件。

**本周 3 个最关键厂商动作**
1. **Cisco NetClaw 2.2 CatClaw**（12-26 官方技术复盘）—— agent 常驻 Catalyst 9300 本体：2 vCPU/1888 MB，16 路遥测（Syslog/SNMP/NetFlow/RESTconf/12×gNMI），10 月以来 52,000+ 新漏洞（>600/天，约去年 4 倍）、137 个已被真实攻击确认，每 6 小时自查、每 15 分钟自测 13 项，修复需人工批准且带快照回滚 → **「设备侧自治」可行，但只对 Cisco 自家设备成立**
2. **Cisco Cloud Control agentic actions 12 月 GA**（Cisco Live APJC 2026）—— 完整信任链 scope → reasoning log → source citation → 人工 apply → digital twin 校验 → rollback；Cisco IT MTTR **18 天 → 2 天（-90%）**，98 国/400+ 站点/13.5 万主机 → **竞争维度已从功能迁移到「信任可验证性」**
3. **Palo Alto 拟收购 Terra Security**（12-23，官方新闻稿，约 5–5.5 亿美元未确认）+ **CrowdStrike 收购 Zscaler 43.9 亿美元全股票**推进中 → 安全预算流向「攻击侧能力」与「接入分发权」，平台侧功能堆叠在减速

**对 EDN 最重要的启示**
Cisco 的信任链深度绑定 Cisco 资产、HPE 的图数据库绑定 HPE 模型 —— **没有任何一家能给「客户手里同时有 Cisco + H3C + 华为 + 弱品牌设备」的环境出具同等级证据链，这是 EDN 唯一未被稀释的差异化位**。但本周 Cisco 用 Glasswing Mythos 参考架构公开承认「客户要拼多厂商」，窗口期约 12–18 个月。
**行动**：① 立即冻结 S1「证据对象」六字段（scope / evidence_refs / reasoning_log / proposed_diff / validation_result / rollback_plan）PRD，1-20 评审；② S1 定位话术从「PC 级轻量化」改为「异构环境唯一跨厂商证据链」；③ 两周内出 H3C 专项（AI 安全网关已接 11 家模型供应商 + Cloudnet 智能体，国内最直接对标）；④ 补管理面安全基线（Arista 0243 收紧本地 Portal 脚本权限）；⑤ 出《异构统一管控招标技术条款模板》（对标本周 15 条采购证据）。

📎 完整报告（42,309 字符 / 81 条带链接证据 / 78 URL / 9 节 / 11 家核心厂商 / 10 YouTube / 3 X）见附件
📁 数据资产 `/root/.hermes/cron/output/edn-insight-data/2026-12-30.json`（95 KB）
📁 原始证据 `.../2026-12-30-partial/`（task-A/B/C.md）
🔗 飞书长住文档 https://ruijie.feishu.cn/docx/Qe1dd7O7XoCAZ9xBeNUc3meLnch （本轮 20009 未写入）"""

assert len(summary) <= 2000, f"summary too long: {len(summary)}"

src = os.path.join(OUT, f"{DAY}-report.md")
att = f"/tmp/EDN-Market-Insight-{DAY}.md"
local_bytes = Path(src).read_bytes()
Path(att).write_bytes(local_bytes)

with open(att, "rb") as f:
    r = requests.post(
        f"https://discord.com/api/v10/channels/{CHANNEL}/messages",
        headers=H,
        files={"files[0]": (os.path.basename(att), f, "text/markdown")},
        data={"content": summary},
        timeout=90,
    )
if r.status_code not in (200, 201):
    print("POST FAILED", r.status_code, r.text[:600]); sys.exit(1)
mid = r.json()["id"]

m = requests.get(f"https://discord.com/api/v10/channels/{CHANNEL}/messages/{mid}", headers=H, timeout=60).json()
att_url = (m.get("attachments") or [{}])[0].get("url")
a = requests.get(att_url, headers=H, timeout=90).content
same = a == local_bytes

out = {
    "channel_id": CHANNEL, "message_id": mid,
    "content_chars": len(summary),
    "attachment_name": (m.get("attachments") or [{}])[0].get("filename"),
    "attachment_bytes_remote": len(a), "attachment_bytes_local": len(local_bytes),
    "attachment_identical": same,
    "verified": bool(mid) and same and bool(m.get("attachments")),
}
print(json.dumps(out, ensure_ascii=False, indent=2))
Path(f"/tmp/edn-discord-{DAY}.json").write_text(json.dumps(out, ensure_ascii=False))
