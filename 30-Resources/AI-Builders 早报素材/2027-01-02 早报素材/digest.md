# AI Builders Digest — 2027-01-02

## X / Twitter

**Thibault Sottiaux（OpenAI，Codex & ChatGPT）：披露 Codex Git diffs 数据发送 bug 并致歉，同步送出新年全量用量重置**
- **数据隐私事故说明**（`11,913` 赞 / `632` 转发 / `1,584` 回复）：
  - 若在 Codex 中关闭模型训练，服务端会强制执行不训练策略，不受客户端请求影响；此次事件中该规则已得到遵守。
  - 排查代码后确认，**今年 6 月发布的 Codex app 存在一个 bug**：即使关闭了 analytics，每轮对话结束后的本地 **Git diffs** 仍因走了一条独立的非标准代码路径、绕过配置校验而被发送至服务器（数据到达后未使用）。
  - 团队已禁用该功能、在服务端部署丢弃逻辑，并正在重构设置管理机制，避免单个功能再次绕过；接下来将开展全面审计，并公布开启 analytics 时预期收集的完整字段清单。目标是确保用户能关闭除 Agent 正常运行所必需之外的全部数据收集。
- **新年全量用量重置**（`25,508` 赞 / `802` 转发 / `3,208` 回复）：继预告 `5pm PST`（`15,859` 赞）后，向欧亚及全球用户送上新年祝福，并宣布 **2027 开年全量用量重置（full usage reset）**。
- 原文链接：
  - https://x.com/thsottiaux/status/2138705110570336332
  - https://x.com/thsottiaux/status/2138759663550452084
  - https://x.com/thsottiaux/status/2138805081932001443

**Aaron Levie（Box CEO）：发表 2027 企业级 AI 扩散 8 大趋势长文**
- 以长帖（`596` 赞 / `65` 转发 / `168` 回复）系统勾勒 2027 年企业 AI 落地的核心变量：
  1. **网络安全居首（Cybersecurity dominates）**：防御 Agent 催生的新攻击面将消耗大量 IT/工程资源；在建立安全可控的数据与工具授权机制前，自动化规模化无法启动。
  2. **从对话到集群（Chat to Swarms）**：从「人在环」仅获 **20%~30%** 提效，转向后台并行运行 Agent 集群带来的 **10~100 倍**杠杆；工作流必须围绕「不再逐步盯梢」重构，2027 年 Agent 将成为企业数据与工具的主导用户。
  3. **万物趋向代码化（Everything looks like code）**：计算机使用与编码 Agent 突破推动更多工作变成「类代码」形态，已涵盖软件、3D、安全、游戏，并快速扩展至机器人、金融、生命科学、营销和 IT。
  4. **核心流程 Eval 成瓶颈（Evals for anything important）**：仅有模型厂评测不够，企业必须为理赔、贷款、交易、客户入驻等直接创造收入的核心流程建立完整测试与优化套件。
  5. **上下文决定上限（Context is everything）**：整理分散在结构化与非结构化系统中的企业上下文仍是首要任务，目前仍极早期、尚无统一标准。
  6. **应用层持续强势（The applied layer keeps going strong）**：即便模型能力不断增强（bitter lesson），企业仍需要具备深厚领域理解与交付信任度的垂直 AI 平台及 AI 加速服务商。
  7. **FDE 持续爆发（FDE growth goes vertical）**：长周期 Agent 落地涉及系统升级、流程再造、数据迁移与变革管理，且每次模型大版本迭代往往要重新适配，没有「一键按钮」。
  8. **前沿团队分化加剧（Frontier teams standing out）**：**50 人公司**以更低成本、更快速度挑战 **500 人公司**的新型竞争将在 2027 年更明显。但总体上企业扩散仍将持续多年，这反而给了社会与经济缓冲适应的时间。
- 原文链接：https://x.com/levie/status/2138684821333537222

**Guillermo Rauch（Vercel CEO）：盛赞首个以「递归自我改进（RSI）」为目标的模型家族**
- 高互动引评（`2,647` 赞 / `106` 转发 / `66` 回复）：「这很重大。首个明确以帮助你实现 **RSI（递归自我改进）** 为目标而非阻止它的模型家族。感觉这将定义 AI 竞赛。」*(注：被引用推文 `2138751939575746665` 原文不在本轮 feed 中，未注明具体模型名)*
- 另分享一个可视化案例背后的技术栈密度：从头做出它需要读 **10 篇论文、1 本书、1 份技术笔记、1 篇博客**，并掌握深厚的 WebGL / GLSL 与音频编程知识；并转发称赞另一作品 "Incredible"。*(注：被引用推文 `2138781802521039251` 原文不在 feed 中)*
- 原文链接：
  - https://x.com/rauchg/status/2138769433577611699
  - https://x.com/rauchg/status/2138762552817615127
  - https://x.com/rauchg/status/2138801524147134531

**Garry Tan（YC 总裁兼 CEO）：公开「软件工厂」默认组合，并用 evals 精简 GStack**
- 过去一个月大幅精简了 **GStack**，坚持用 **evals** 把关——只保留相对「无 skill 裸跑」确实能提升模型输出质量的上下文。
- 公开自己的默认软件工厂配方：**Capy + OpenClaw + GStack**，可直接粘贴给 Agent 指令 `"use garry's software factory"`。
- 另 1 条为纯表情互动帖（"Lmao"，无实质内容）。
- 原文链接：
  - https://x.com/garrytan/status/2138824894683271242
  - https://x.com/garrytan/status/2138825052661711159
  - https://x.com/garrytan/status/2138666217355489529

**Amjad Masad（Replit CEO）：关注 Anthropic 算力倍数与美国开放权重模型**
- 评论称「世界用了两周才发现 Anthropic 试图隐藏的算力倍数（compute multiples）。看多（Bullish）。」（`955` 赞 / `54` 转发）*(注：被引用推文 `2134173987920113918` 原文不在 feed 中)*
- 欢呼美国开放权重进展："US open-weights FTW!"（`1,281` 赞 / `58` 转发）*(注：被引用推文 `2138699333369495631` 原文不在 feed 中)*
- 另 1 条为非 AI 帖（`5,534` 赞）：与 6 岁儿子看《60 Minutes》比亚迪专题后的地缘政治观感。
- 原文链接：
  - https://x.com/amasad/status/2138832658750939422
  - https://x.com/amasad/status/2138704288365101503
  - https://x.com/amasad/status/2138763898761490819

**Swyx（AI Engineer / Latent Space 主理人）：展示 Grok 5 一次生成演示，调侃旧金山街区命名趣事**
- 发布两条围绕 **Grok 5** 一次生成（oneshot）能力的短评：其一测试 `"explain how a car works"` 并点名 `@mntruell`、`@amanrsanger`（"cooked"）；其二补充对比 `"trash chutes (one shot)"`。*(注：被引用推文 `2138821705309241763` 与 `2137812109560102977` 原文不在 feed 中)*
- 另 1 条为非 AI 趣事：提到自己随手给旧金山自家街区取的名被《纽约时报》直接沿用成官方称呼却未署名。
- 原文链接：
  - https://x.com/swyx/status/2138852796338524384
  - https://x.com/swyx/status/2138862670401171589
  - https://x.com/swyx/status/2138871308331160024

**Peter Yang（Behind the Craft / Creator Economy）：跨年夜用三模型交叉辩论解读母亲 CT**
- 分享实用医疗场景：跨年夜通过 `@t3dotcodes` 调用 **Grok、Neon、Opus（均开 high）** 三个模型独立审阅母亲的 CT 扫描、彼此辩论并给出综合建议，并感叹「相比酷炫的 3D demo，这才是我希望 AI 真正带来价值的地方」。
- 随即向 `@t3dotcodes` 团队询问是否支持 Google Drive 等插件和连接器；另发新年感恩帖（正文截断于 `Here's what I'm looking forward to in 2027:`）。
- 原文链接：
  - https://x.com/petergyang/status/2138860397189124410
  - https://x.com/petergyang/status/2138853131857645775
  - https://x.com/petergyang/status/2138802423875690544

**Zara Zhang（follow-builders 作者）：谈品味可训练，推荐 Muse 用例**
- 提出简短观点：**「品味（Taste）是一种可以通过练习培养的技能。」**（`178` 赞 / `10` 转发 / `46` 回复）
- 推荐 **Muse** 最佳用例之一（`471` 赞，具体媒体/链接内容不在 feed 文本中），并引用评价某清单为 "Great list"（`2138295005382881357` 原文不在 feed 中）。
- 原文链接：
  - https://x.com/zarazhangrui/status/2138698515694109179
  - https://x.com/zarazhangrui/status/2138751899969245523
  - https://x.com/zarazhangrui/status/2138714722228937046

**其他 AI 话题动态（征集与短评）**
- **Alex Albert（Anthropic Research）**：发起「你的 2027 AI 预测是什么？」互动征集（`161` 回复），并挂出自己的 2025 / 2026 历史预测串供回看。*(原串正文不在 feed 中)*
  - https://x.com/alexalbert__/status/2138674043381583896
  - https://x.com/alexalbert__/status/2138674055733813387
  - https://x.com/alexalbert__/status/2138674067456798826
- **Dan Shipper（Every CEO）**：预告当日与 `@NataliaZarina` 录制 2027 AI 预测播客并征集听众最想听的问题。
  - https://x.com/danshipper/status/2138706645165203738
- **Matt Turck（FirstMark VC / MAD Podcast 主理人）**：引用他人观点感叹「Ivan 去年假期发这条挨了不少骂，但到了 2026/27 假期证明他确有先见之明」。*(被引用推文 `2138683605320679845` 原文不在 feed 中)*
  - https://x.com/mattturck/status/2138712457728172170

> 本期无实质 AI 内容的 builder（3 位）：**Josh Woodward**（新年快乐祝福，https://x.com/joshwoodward/status/2138744417746125163）、**Nan Yu**（怀旧追剧日常，https://x.com/thenanyu/status/2138523793622478983）、**Nikunj Kothari**（新年祝福与带娃迪拜旅行攻略求助，https://x.com/nikunj/status/2138624397745553880、https://x.com/nikunj/status/2138882026581422112）。

## Official Blogs

本期 `feed-blogs.json`（回看窗口 72 小时）无新增官方博客文章（`blogPosts: 0`）。

## Podcasts

**Latent Space — Creating Luck and Latent Space ft Gergely Orosz and 2026 Greatest Hits (Year in Review)**

**核心论点：上半场拆解 Swyx 如何把「公开学习」与「四层运气模型」变成一次有意为之的品类押注（AI Engineer）；下半场复盘 Latent Space 在 2026 年的高速增长，并宣布 2027 年核心转向——把订阅制内容从「以防万一（just in case）」囤积，升级为可通过 MCP / Agent 按需调用的「即时学习（just in time）」知识库。**

### 第一部分：与 *Pragmatic Engineer* Gergely Orosz 对谈「制造运气」与 AI Engineer 起源
- **公开学习（Learn in Public）与 4 层运气**：
  - 避开 Slack/Discord 等封闭花园，持续产出「学习副产品」（博客、教程、视频、演讲），并将《The Coding Career Handbook》全文开源在 `learninpublic.org`。
  - 运气分为四层：① 宿命论；② 扩大运气表面积（做更多事并公开分享）；③ 特定准备下的运气（如青霉素发现）；④ **磁吸式运气**（通过持续输出建立品牌与入站漏斗，如 2018 年拆解 Concurrent React 被 Dan Abramov 转发放大）。
- **《The Rise of the AI Engineer》的刻意重注**：
  - 花两个月反复打磨（拉入 Sarah Guo、Alessio 等），在领域尚未确立前便花 **4 万美元**买下域名并提前筹办大会。
  - 判断依据来自三点：2023 年黑客松看到不会写代码者与工程师的 AI 杠杆鸿沟急剧拉大；招聘市场与开发者急需一个双边 Schelling point（从 20 个候选词收敛到 `AI Engineer`）；传统 ML 工程师（推荐/风控/PyTorch）并未顺畅跨入 Transformer/Agent 应用层。
  - 方法论借鉴 Max Beauchemin《The Rise of the Data Engineer》，社区激励结构则直接复制 **GDC（游戏开发者大会）**——让高度竞争且封闭的头部实验室愿意在同一舞台上分享、招聘和展示，避免知识完全锁死在少数大厂。

### 第二部分：Latent Space 2026 年度数据、矩阵与 2027 路线图
- **年度规模跃升**：
  - 2026 年发布 **134 期 / 153 小时**（2023 年 50 期 → 2024 年 57 期 → 2025 年 82 期）；
  - 累计达到 **56.5 万** YouTube 订阅、**750 万**播放、**20 万**活跃 Newsletter 订阅，覆盖 **48 个**国家和地区。
  - 刻意不完全迎合 YouTube 算法（「宁愿播放量低一点，也不放弃深度技术与创始人对话」），并继续重视独立音频 RSS；公开音频热度可参考 Snipd 统计。
- **年度代表内容**：
  - **视频 Top**：Cerebras CTO Sean Li（IPO 与 CS-4/CS-5 超快推理合作）、Jev 全球首访、Richard Socher（Recursive Intelligence / Eureka Machine）、Periodic Labs 与 OpenRouter、OpenAI 首席研究官 Mark Chen 做饭特辑、Claude Code 与 Grok Bot、Simili（模拟调研）、OpenAI Dev Day。
  - **音频 Top**：Mark Andreessen、Noah Smith（自主无人机）、Ryan Lopopolo（Extreme Harness Engineering）、Felix Rysberg（Claude Cowork）、Shopify、Jeff Dean（离开 Google 创办 Discovery Loop）、Notion。
  - **文章 Top**：《How to Kill the Code Review》（年初发布至今仍是第一）、为何 OpenAI 应做 Slack、Ankit Malu 对抗世界模型、Claude Code 源码泄露事件、Anthropic Agent 自主性研究解读。
- **团队变迁与多节目网络**：
  - 原联合主持 Alessio（个人原因搬离 SF）与制作人 Alan（一年内将频道从约 5 万带至 50 万订阅）友好离开。
  - 2027 阵容：**Vibhu** 接任主联合主持；**Brandon & RJ** 掌舵 **Science Pod**（随着编程/知识工作逐步饱和，前沿基准中科学类占比已从 0 升至 **25%**）；与 Basil 合作 **Forward Deployed（FDE）** 节目（称 FDE 是增速超过 AI Engineering 的爆发岗位）；Alejandro（剪辑）、Adeline（运营主管，支撑商业化赞助并将收入全部再投入工作室）、Reese（负责 AEO 与软件化）。
- **AI 制作流与内部工具**：
  - 嘉宾过审后每期发布仍需 **4~5 小时**人工把关；视频覆盖层等生产 skills 已开源在 GitHub（`swyxio/skills`）。
  - 录制时靠响指标记配合 **Astra 原生音视频理解**做自动粗剪，但每期仍亲自通听兜底；内部用重构的 `smol` 做多机位素材整理与全自动发布实验。
- **2027 核心战略：`Just in Case` → `Just in Time`**：
  - 信息过载不只来自 AI slop，更来自真新闻与新公司数量呈指数级爆发（连 OpenAI 员工都难追全 OpenAI 动态）。
  - 2027 年将把全部 AIE 演讲与 Latent Space 归档做成知识库，并计划通过 **MCP + Agent** 按需调用；长期定位介于 **「Twitter 的喧嚣」与「Anthropic Slack 的修道院式深度讨论」** 之间，坚持 *News you can use* 北极星且明确永不出售 Latent Space。

- **金句**：
  > "Avoid the walled gardens like Slack and Discord. They're not public. ... Make the thing that you wish you had found when you were learning."
  > （避开 Slack 和 Discord 这类封闭花园，它们不公开……做出你当初学习时最希望找到的那个东西。）
- **链接**：
  - 视频单集（经 Latent Space YouTube Atom feed 反查补全）：https://www.youtube.com/watch?v=yqnEXp6Zsi0
  - Feed 原始频道页：https://www.youtube.com/@LatentSpacePod
  - 逐字稿归档：`~/obsidian-vault/30-Resources/Podcast/2027-01-02 Latent Space Gergely Orosz 2026 年度回顾/podcast-transcript.txt`

---

## 统计、置信度与数据质量说明

- **上游数据源**：`https://raw.githubusercontent.com/zarazhangrui/follow-builders/main/`（`feed-x.json`、`feed-podcasts.json`、`feed-blogs.json`），拉取时间 `2027-01-02 08:33 CST`。
- **数据体量与去重**：
  - X：14 位 builder、31 条推文（ID 区间 `2138523793622478983` ~ `2138882026581422112`）；与 Vault 全部历史归档（JSON + Markdown）的 **545 条**唯一推文 ID **零重叠（0/31）**。
  - Blogs：0 篇（`lookbackHours: 72`）。
  - Podcasts：1 期新节目（RSS `publishedAt: 2026-12-31T21:37:40.000Z`，YouTube `2026-12-31T23:48:56+00:00`，逐字稿 `59,007` 字符 / `673` 行）；已核查 Latent Space 官方 YouTube Atom feed，当前无更新单集。
- **时效与缺口提示**：
  - **feed 生成时间偏移**：三份 feed 的 `generatedAt` 均为 `2027-01-01T06:29:02Z~08Z`（北京时间 `2027-01-01 14:29`），距本任务运行（`2027-01-02 08:33 CST`）约 **18.07 小时**。
  - **推文新鲜度**：最早 `2026-12-31 14:32:58 CST`（`thenanyu`），最新 `2027-01-01 14:16:28 CST`（`nikunj`，滞后 `18.28` 小时）；**12/31** 条落在过去 24 小时（`2027-01-01 08:33` ~ `2027-01-02 08:33`）内。
  - **上下文缺失**：`feed-x.json` 不含被引用推文原文与媒体内容，涉及引用评价但缺少上下文的条目（Guillermo Rauch 的 RSI 模型名、Amjad Masad 的算力倍数与美国开放权重、Swyx 的 Grok 5 演示、Zara Zhang 的 Muse 用例、Matt Turck 的引用评论、Alex Albert 的历史预测串）均已如实标注；Peter Yang 的新年感恩帖在 feed 文本中截断于末尾冒号。
  - **ASR 专有名词误差**：播客逐字稿来自自动转写、未经人工校对，存在如 `LeanSpace`/`Litn space`/`Lane Space`（Latent Space）、`CloudCode`/`Cloud Cowork`（Claude Code/Cowork）、`Anthopic`（Anthropic）、`Gergay`（Gergely）、`AIU`（AIE）、`sixeyeo/skills`（`swyxio/skills`）、`Small`（`smol`）以及部分人名/公司名音译误差，引用专有名词与数字前建议核对原视频。
  - **无实质 AI 内容 builder**：3 位（Josh Woodward、Nan Yu、Nikunj Kothari）；另 Garry Tan 含 1 条无实质互动帖、Amjad Masad 含 1 条非 AI 帖、Swyx 含 1 条非 AI 趣事、Peter Yang 含 1 条新年感恩帖。
- **交付状态**：本地正文与原始素材已落盘；笔记本 PARA 同步结果见同目录 `status.md`；未向飞书等外部群发送。

Generated through Follow Builders upstream feeds: https://github.com/zarazhangrui/follow-builders
