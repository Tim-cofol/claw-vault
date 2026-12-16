# EDN 周报 2026-12-16 取证共享说明（所有子任务必读）

## 背景（每个子任务都要知道自己在为什么服务）
锐捷 EDN 是企业级网络软件平台，7 个服务模块：
- S1 网络统一管控与数据平台（多厂商异构统一管控、PC 级轻量化部署、IP 全生命周期、端口盲插）
- S2 多网多业务安全隔离（策略服务链、安全编排）
- S3 业务随身行（终端/用户/策略随行）
- S4 关键业务体验保障（音视频、应用体验）
- S5 SD-WAN / SD-Branch（LAN-WAN 融合、智能选路、应用会话级分析、Mesh）
- S6 终端统一管理
- S7 未命名
下一代方向：**SaSo**（Service as Software Outcome，按效果付费）+ **Agentic Ops**（AIOps → Agentic Mesh，Network Expert As A Service）。
产品节奏：2 月 SD-Branch + 会话级可视 → 4 月安全 SD-WAN 基础 → 6 月 AEM 质差分析 + 安全策略 → 9 月 Mesh 组网 → 6 月起海外切纯订阅。

**你要找的是「外部市场坐标 + 演进方向信号」，不是新闻摘要。** 每条证据要能回答：对 EDN 的哪个模块（S1-S7 / SaSo / Agentic Ops）构成信号、是什么性质的压力（竞争威胁 / 需求验证 / 技术路线确认 / 生态位机会）。

## 时间窗
**2026-12-09 ~ 2026-12-16**（含 12-09 之后全部）。今天 2026-12-16。
判定事件日期用**原文发布日期**，不是搜索索引日期。Tavily 索引日期可能比原文早一天。

## 工具硬规则
1. **必须用 `tvly search`（Tavily CLI）做时间窗**：`tvly search "<query>" --time-range week --topic news --max-results 15 --json -o <file>`
   - 禁止叠加 `--start-date` / `--end-date`（API 会拒绝，且 `-o` 不落文件）。
   - 每条 query **立刻落一个 raw 文件**，用包装器：`bash /tmp/edn-week/runq.sh <slug> "<query>" --time-range week --topic news --max-results 15`
   - 你自己的 raw 目录见下方「产出路径」。
2. **官方原文用 SupaData**：`mcp__supadata__supadata_scrape`（工具是 deferred tool，先 `tool_search` + `tool_describe` 拿 schema，再 `tool_call`）。
   - `HTTP 429 limit-exceeded` → **立即停止所有 SupaData 调用**，全部转 `web_extract`。
   - `HTTP 401 unauthorized`（付费墙）→ 换镜像站（Business Wire / CNA / Investing.com），**不要重试同一 URL**。
   - `HTTP 404 not-found` → 多半是 Tavily 截断了长 URL，用 `rawpool.py --longest <prefix>` 从 raw 池找回完整 URL 再试。
3. **`web_extract` 仅在 SupaData 失败时用**，一次最多 5 个 URL。批量返回顺序**不保证**与请求顺序一致，按返回对象的 `url` 对齐，不要 zip 同序假设。
4. **不要靠记忆**。所有厂商动作、时间、金额、产品名必须有本周来源链接。

## 落盘铁律（比报告漂亮更重要）
**取证结果必须先落盘，再做汇总。** 母 agent 的综合分析阶段有 provider 超时风险，历史两轮（11-18 / 11-25）都是取证成功、分析崩溃。

每个子任务必须产出（缺一不可）：
1. `<你的 raw 目录>/*.json` —— 每条 tvly query 一份 raw
2. `/root/.hermes/cron/output/edn-insight-data/2026-12-16-partial/task-<A|B|C>.md` —— 证据清单（Markdown）
3. `/root/.hermes/cron/output/edn-insight-data/2026-12-16-partial/task-<A|B|C>.json` —— 同内容结构化（证据数组）

**不要写长报告。** 你的最终返回值（summary）也要是证据清单，不是分析报告。分析由母 agent 做。

### 证据条目 schema（md 和 json 都用这个）
```json
{
  "date": "2026-12-11",
  "vendor": "Fortinet",
  "domain": "SASE-SSE",
  "dimension": "产品|技术|市场|服务",
  "source_type": "official|media|financial|official-social|youtube|analyst",
  "title": "...",
  "url": "https://...",
  "summary": "一句话事实（带具体数字/产品名/日期）",
  "confidence": "H1|H2|H3",
  "edn_link": "S1/S2/S3/S4/S5/S6/SaSo/Agentic Ops"
}
```
- `H1` = 官方原文/公告/财报数字可直接核验
- `H2` = 行业媒体/分析师一致口径的二手报道
- `H3` = 推断/单源弱信号
- `summary` 必须是**事实陈述**，不是评价。

## 日期解析（不要自己重写，用现成脚本）
`/root/.hermes/skills/productivity/edn-weekly-cron-ops/scripts/rawpool.py` 内置多格式日期解析器 `pdate`。
用法：`python3 /root/.hermes/skills/productivity/edn-weekly-cron-ops/scripts/rawpool.py --stats --dir <你的raw目录>`
或 `--longest <url前缀>` 找回被截断的完整 URL。
**`published_date` 为 None 是常态（可能占 40%+），单独计数，不要当窗口外丢掉；用 SupaData/web_extract 抓原文里的日期来校准。**

## 证据量硬指标
- 子任务 A：≥ 25 条带链接证据，覆盖 5 家厂商
- 子任务 B：≥ 20 条带链接证据
- 子任务 C：≥ 25 条带链接证据
去重按 URL 去重。同一官方稿支撑多个能力可以，但**不要把同一事件转载计多次**。

## 噪声陷阱（务必规避）
- `Juniper` 单独查 → 出版品牌 HarperCollins。要用 `"Juniper Mist AI campus"` 这类限定词。
- `Aruba Central release notes` → Xbox / Fortnite 帖子。用 `"HPE Aruba"` + 能力词。
- 单独查 `Nile` → 西尼罗河病毒。用 `"Nile Security"` 或按 URL 过滤 `nilesecure.com`。
- 小厂商 `--include-domains` 往往返回 0 条窗口内命中（官网 newsroom 不带 published_date）。**不要据此判定「无信号」**，改走三条破局路径：
  1. 查母公司新闻稿里嵌的子品牌动作（如查 `HPE` 看是否提到 Aruba Central / Mist 集成）
  2. 查分析师/行业媒体横向盘点稿（techaisle / voicendata / convergedigest / CRN / Network Computing）
  3. 从别家稿子里反查（同一篇 MSP 稿常同时列出 Cisco SD-Access / Juniper Mist / Aruba Central / Arista CloudVision）
- 厂商本周真的没信号 → 在证据文件里写「无信号」并列出已查 query，**不要用旧料充数**。

## 其它
- 中文厂商（Huawei / H3C）优先中文 primary（华为企业业务、新华三官网新闻），英文不足时用中文补。
- YouTube 视频的发布日期在 watch 页 `dateText` 里（`"dateText":{"simpleText":"Oct 28, 2026"`），`uploadDate`/`publishDate` 在当前 HTML 不存在。
- 总耗时 ≤ 22 分钟（母 agent 还要做分析和交付）。**时间到就把手里已有的落盘，宁可少几条也不要一条不交。**
