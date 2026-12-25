# 2026-12-25 播客笔记｜AI & I by Every《How Sahil Lavingia Built an IRS App With Claude》

- 归档时间：2026-12-25（日报 cron 档 1 自动归档）
- 节目：AI & I by Every（`@EveryInc`，YouTube 播放列表 The Every Podcast）
- 视频：<https://www.youtube.com/playlist?list=PLuMcoKK9mKgHtW_o9h5sGO2vXrffKHwJL>（YouTube oembed 独立核验：标题「The Every Podcast」，作者「Every」/ `@EveryInc`；**单集 video_id `01MA51MA3AWSEDE2M8QFGPVQAF` 的 oembed 返回 Bad Request**，单集链接暂不可独立核验，播放列表层已核验）
- 逐字稿：`podcast-transcript.txt`（31,705 字符 / 1,085 行，sha256 `dc4a35194fcba508…`）
- 来源：2026-12-25 08:03 早报 autopilot（SUP-218）抓取窗口，落盘于 `/root/multica_workspaces/supertim-6442b257efff/sup-218-f78135043697/workdir/digest.json`（`podcasts[0].transcript` 内嵌）
- 节目发布时间：2026-12-23T14:00:00Z（feed 里的 `publishedAt`）

## 核心要点

- **主线**：Sahil Lavingia（Gumroad 创始人）讲自己如何用 Claude 为美国国税局（IRS）做应用，把一个「没人愿意碰」的政府系统变成可交付的产品。
- **IRS 的「时间感」是核心梗**：开场即调侃 IRS 对时间的认知——「每次跟他们说我们的团队做完了，他们会说，什么意思做完了？」；Lavingia 预判对方要说的下一句话（「我已经实现了你的反馈」）并抢先说完。**这不是效率笑话，是流程约束的具象化。**
- **与政府系统打交道的工程现实**：技术本身不是难点，难点在流程、合规与极长的反馈周期；把「做完了」变成可验证状态，靠的是可追溯的交付物，而不是口头承诺。
- **独立开发者的规模化路径**：用模型把「一个人能承接的系统复杂度」抬上去，从单点产品切入高摩擦市场。

## 归档原因

本期早报 SUP-218 **抓取侧成功、投递侧失败**——autopilot 在 08:04 完成抓取（17 builder / 34 推文 / 1 播客 / 0 博客），但 08:43 网关看门狗自杀（`loop_liveness_watchdog`，exit 75）导致 ACP 会话被切断，**飞书与 Discord 均零送达**，issue 评论只剩一条 `-32603 Gateway disconnected`，无 `om_x` 证据。

抓取产物只存在于 autopilot 每轮重建的 workdir `digest.json` 中，明天会被下一轮抓取覆盖。按 skill 档 1 规则直接入 Vault 留副本。

## 已知限制

- 逐字稿来自中央 feed 的自动转写，**未经人工校对**，专有名词与数字可能有转写误差（开头即出现 "Saho's" 这类人名转写错误，实为 Sahil）。
- 单集 video_id 的 oembed 校验失败，只有播放列表层核验通过。
- 推文素材同批另见 `30-Resources/AI-Builders 早报素材/2026-12-25 早报素材/`。
