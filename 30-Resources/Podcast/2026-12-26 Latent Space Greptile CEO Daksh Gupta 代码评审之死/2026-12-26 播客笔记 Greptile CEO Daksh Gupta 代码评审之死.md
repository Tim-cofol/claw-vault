# 2026-12-26 播客笔记｜Latent Space《The Death of Human Code Review? — Greptile CEO Daksh Gupta》

- 归档时间：2026-12-26（日报 cron 档 1 自动归档）
- 节目：Latent Space（`@LatentSpacePod`，Swyx / Matty 与嘉宾对谈）
- 标题（feed 与 oembed 独立核验一致）：The Death of Human Code Review? — Greptile CEO Daksh Gupta
- 单集视频：<https://www.youtube.com/watch?v=-qR0XiuQCDo>（YouTube oembed 独立核验通过：标题完全一致，作者 `Latent Space`）
- 逐字稿：`podcast-transcript.txt`（119,084 字符 / 1,329 行，sha256 `cae8fde4299eb334…`）
- 来源：2026-12-26 08:03 早报 autopilot（SUP-219）抓取窗口，落盘于 `/tmp/raw-pods.json`（`podcasts[0].transcript` 内嵌，同内容亦见 `/tmp/fb-digest.json`）
- 节目发布时间：2026-12-24T19:22:22Z（北京时间 12-25 03:22）

## 核心要点

- **主线**：Greptile CEO Daksh Gupta 谈「当写代码变便宜之后，什么才是软件工厂真正的闸门」。答案是**验证**，而不是生成。
- **「每个洞察都是折旧资产」**：他明确说 PMF 是"租来的、随时可能失去"，任何产品改进只有大约三个月的有效期——因为基础模型本身在持续变好，昨天的差异化明天就被抹平。
- **规模与位置**：Greptile 现在每天处理 GitHub 全部 PR 的约 **2%**，服务约 **10,000 家公司**（点名 Nvidia、Coinbase、Scale AI）；他称去年有约 10% 的 GDP 增长来自推理。
- **真正的威胁定义**：不是"又一个代码生成器"，而是**一个持续稳定比 Greptile 好 5% 的验证器（validator）**——如果有人能做出一个"始终好 5%"的校验器，那才是实打实的威胁。
- **终极目标**：让**受监管的大银行敢自动合并资金流变更**（automerging a change to flow of funds）。他把这定义为"验证问题被解决"的那一天——这也是标题"The Death of Human Code Review?"的落点。
- **Validation Bench**：Greptile 刚发布 v6 与自家 benchmark，他自嘲"自己出的基准自己当然最好"，但强调开源、可被质疑与扩展。

## 归档原因

本期早报 SUP-219 **抓取与投递同时完成**，但投递目标是**备用 DM 会话**（`oc_be84271e8d62158fb38ae9a07b41abd6`），不是配置的指定会话 `oc_d5de551525d3a4ae9e1a52815bb9a92b`——主应用租户授权已连续失效 25 天（`10014 app unauthorized`）。抓取产物只存在于 autopilot 每轮重建的载体里（`/tmp/raw-pods.json` 明天会被同名覆盖），按 skill 档 1 规则直接入 Vault 留副本。

## 已知限制

- 逐字稿来自中央 feed 的自动转写，**未经人工校对**：开头即出现 "Greptyle"（应为 Greptile）、"PMF"（应为 PMF，但上下文残缺）等转写误差，专有名词与数字可能有误。
- feed 未提供单集 URL（只给了频道 `https://www.youtube.com/@LatentSpacePod`），单集链接 `-qR0XiuQCDo` 来自 autopilot 交付正文并经 oembed 独立核验通过。
- 推文素材同批另见 `30-Resources/AI-Builders 早报素材/2026-12-26 早报素材/`。
