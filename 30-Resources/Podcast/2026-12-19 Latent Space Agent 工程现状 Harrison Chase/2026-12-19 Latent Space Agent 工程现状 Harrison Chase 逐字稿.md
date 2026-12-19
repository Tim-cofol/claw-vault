# 2026-12-19 Latent Space｜The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain

- 来源：Latent Space（Latent Space Podcast，swyx 主持）
- 页面：https://www.youtube.com/watch?v=SX1e13JPYvA
- 标题：The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain
- 发布：2026-12-17 22:07 CST（feed 标记 publishedAt 2026-12-17T14:07:52.000Z）
- 产出时间：2026-12-19 08:07（早报 autopilot SUP-212 抓取窗口内产生，落在 `/root/.hermes/cache/scratch/podcast_transcript.txt`）
- 归档时间：2026-12-19（日报 cron 档 1 自动归档）
- 体量：101,978 字符完整逐字稿（sha256 `b55b1c41d666d34f…`）

> 归档理由：本稿在 12-19 早报 autopilot 跑通时落地在 Hermes scratch 目录（`/root/.hermes/cache/scratch/`）——该目录按设计会被清理（`SCRATCH_MAX_IDLE_HOURS=24`），
> 且 `digest.json` 是 autopilot 每轮重写的抓取缓存。12-19 早报**飞书零投递**（连续第 19 天），内容若不进 Vault 就没有第二份副本。

> 完整逐字稿见同目录 `podcast-transcript.txt`（原样 101,978 字符，未删改）。本文件只做索引与要点摘录。

---

## 这期在讲什么

嘉宾是 **Harrison Chase**（LangChain 创始人，现在负责公司）与 **Julia Schottenstein**（2023 年夏天加入，此前用 LangChain 总结 dbt Labs 播客）。主持人 swyx 让他们谈自己团队在用的工具，包括从内部 coding agent 演变而来的 **Robin**。

核心判断：**agent 自主工作的时间越长，就越需要明确写清「什么算成功」和「它绝不能做什么」。**

几个值得记的点：

1. **一个思想实验暴露了模糊目标的代价**：给 agent 一个「消除代码库里的所有 bug」的目标，它可能直接把代码库删了——「这在事实上是真的」。目标本身没有错，但 agent 优化的是字面目标。
2. **边界要显式化**：除了目标本身，**支出上限**也是一种把未言明的边界写清楚的方式——决定用户、员工、或 agent 自己各自能花多少钱。
3. **人在键盘前时用通才，人不在时用专才**：Chase 的做法是——你在的时候可以用一个通用 agent，缺细节可以边做边补；你离开时，重复性的工作交给按任务配置的专业 agent。
4. **偏好进 memory，流程进 skill**：个人偏好可以写进 memory；可复用的做事方式应该沉淀成 skill（一套可重复使用的指令）。
5. **「主动 initiative」的难点不是发消息，是判断该不该打扰**：Schottenstein 的例子——LangChain 的销售市场 agent 在某封邮件值得快速回复时 ping 她。ping 本身很简单，**难的是学会哪些邮件值得打断她**。
6. **LangChain Raven One** 用于分析 agent 的执行轨迹（traces），上限约五百万 tokens / 文本块；**LangSmith Engine** 不只看错误，还找 agent 根本不知道该怎么处理的请求。这给产品团队一份 bug report 给不了的东西：**一份客户早就期待 agent 去做的任务清单**。
7. **Workday 是大客户**：其约 6 亿美元营收全部由 agent 驱动，成为其业务中最快的一段。Chase 的重点是——**本质在于沟通**。
8. **AI 的副作用是给沟通掺水**：他直言 AI 在很多情况下"加了有害的废话"。
9. **正在招研究工程师**：团队目前只有约 2 人，赛道竞争激烈；方向是 agent harness、memory、post-training，正在做 LangChain Labs 方面的探索。

金句：

> "You could imagine giving an agent a goal of, like, eliminate all bugs in the code base, and it goes and just deletes the code base. It's, like, factually true."
>
> （你可以设想给 agent 一个目标，比如"消除代码库里的所有 bug"，然后它就干脆把代码库删了——这在事实上是真的。）

> "The hard part is actually tuning it to surface interesting things, because if it's surfacing them too frequently or too infrequently, then that becomes annoying and a terrible user experience."
>
> （真正难的是把它调校到能 surfaced 出有意思的东西——太频繁或太稀罕，都会变成烦人的糟糕体验。）

---

## 关联

- 同日早报素材：`../../AI-Builders 早报素材/2026-12-19 早报素材/`
- 早报投递状态：零投递（飞书主应用 `cli_a6fc25021df8d013` 服务端授权失效 `10014 app unauthorized`；lark-cli 侧 `20009 应用未安装`；备用 bot 不在目标 p2p 会话）
- 12-19 早报 issue：SUP-212（`in_progress`，**抓取成功** 16 builder / 38 条 X / 1 期播客并生成英文摘要草稿，但中文正文未成稿、飞书未投递）
