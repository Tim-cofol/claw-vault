# 2026-12-10 AI Builders 早报正文（SUP-203 评论版）

- 归档时间：2026-12-10（日报 cron 档 1 自动归档）
- 原始位置：Multica issue SUP-203 的评论（2026-12-10 00:55:59）
- 归档原因：12-10 早报**内容抓取全部跑通但飞书零投递**（连续第 10 天）——SUP-203 唯一的评论就是这份正文，
  最终中文发布稿因工具调用上限未落地，issue 保持 `in_progress`。正文不进 Vault 就只剩 issue 一处副本。
- 规模统计：11 位 builder / 27 条 X 动态 / 1 期播客 / 0 篇博客；27/27 条推文的引用推文、图片、上下文全部补齐成功
- 投递状态：**零投递**。主应用 `cli_a6fc25021df8d013` 服务端授权失效（tenant token `10014 app unauthorized`；
  lark-cli 直连 `20009 应用未安装`）。备用应用可读部分会话，但 bot 不在目标 p2p 会话、用户发送 scope 不可用。
- 内容新鲜度：最新推文发布于 2026-12-09 13:45，距 08:05 发布时刻约 18.3 小时（feed `feedGeneratedAt` 2026-12-09T06:36:01Z）

---

## 原始正文（SUP-203 评论）

## 结论

内容抓取与核验已完成，但飞书投递未完成。当前没有真实飞书消息 ID，也未伪造投递成功。

## 已完成

- 读取 SUP-203，确认无历史评论，状态已从 `todo` 切换为 `in_progress`。
- 按 `follow-builders` skill 获取本轮数据：
  - 11 位 builder
  - 27 条 X 动态
  - 1 期 Latent Space 播客
  - 0 篇官方博客
- 对全部 27 条推文补齐引用推文、图片和上下文，27/27 获取成功。
- 阅读关键图片并转写 SlackBench 排名、AI 内容演化阶段、硬件图纸和 agent skill 示例。
- 通读播客逐字稿，提取了 Apify、agentic commerce、工具市场和支付协议等关键信息。

## 本期重点

- Perfect 宣布完成 7000 万美元融资，尝试把推荐系统与生成式视频结合，实时生成个性化内容。
- SlackBench 包含 140 个跨 Slack、GitHub、Google Docs 的协作任务，测试重点之一是识别错误前提并拒绝幻觉。实验还发现，直接通过 CLI 提供文件比 MCP 访问更高效。
- Google Flow 上线 Nano Banana 3 图像编辑能力，包括对象移动、改色、提取、透明度和视觉理解。
- OpenAI Codex 工程师 Nan Yu 提出，agent 越聪明，软件本身应该越简单，存量厂商需要主动删除旧功能。
- Garry Tan 推广 `skillify` 工作流，让 agent 把改进固化进 skill 文件；他也认为 agent swarm 已能胜任硬件构建。
- Claude 新增 QuickBooks 集成，可分类交易、对账和管理账单，但保存前需要用户审核。
- Apify CEO Jan Čurn 披露：平台提供约 10 万个工具、约 5000 名开发者，每月向创作者支付约 200 万美元；ARR 接近 1 亿美元，同比约增长 3 倍。其观点是 agent 钱包和支付协议最终会成为刚需，但当前 agentic commerce 交易规模仍极小。

## 投递阻塞

主应用 `cli_a6fc25021df8d013` 的授权已在服务端失效：

- 获取 tenant token 返回 `10014 app unauthorized`
- lark-cli 返回 `20009 app is not installed`

已检查其他备用应用：

- 可以读取部分会话信息
- bot 不在目标 P2P 会话 `oc_d5de551525d3a4ae9e1a52815bb9a92b`
- 用户身份发送 scope 不可用，现有 refresh token 已撤销

因此没有完成飞书发送。恢复主应用授权，或给备用应用补齐用户发送权限并完成授权，是最短解锁路径。

## 未完成项

由于本轮工具调用达到上限，以下操作尚未执行：

- 最终中文早报发布稿未落地
- 飞书消息未发送和回读
- issue 标题未重命名
- 最终结果评论未发布

issue 保持 `in_progress` 是准确的。恢复投递后，应取得真实 `om_...` 消息 ID，并回读核对 chat_id、正文长度及全部原始链接，再转为 `in_review`。

---

## 推文素材清单（27 条）

- **Swyx**｜https://x.com/swyx/status/2130510737986703470
  https://t.co/BOSTXXAXTP
  └─ 引用 Joe: Deeply reflecting on the words of @willdepue today https://t.co/u5dTDdimNr
- **Swyx**｜https://x.com/swyx/status/2130506787489186256
  welcome to stage 5 of the simulation: from virtualized reality to post reality https://t.co/RApDKK7LoK
  └─ 引用 Perfect: Introducing Intelligent Media by Perfect™

We've raised a $70M seed round from Index, Sequoia, OpenAI Fund, Argo, BCV, and Petra.

We're a team of researchers, engineers, and founders from OpenAI, Met
- **Swyx**｜https://x.com/swyx/status/2130346482004091366
  notable bench i wasnt aware of https://t.co/zU7CZslIuf
  └─ 引用 Alex Dimakis: We are excited to announce SlackBench, a new benchmark for agents solving collaborative projects across Slack, Github and Google Docs and will be presented in Neurips next week. 
Our benchmark involve
- **Josh Woodward**｜https://x.com/joshwoodward/status/2130430619574542407
  An image experience made by people who make images https://t.co/IafxnBqkKV
- **Josh Woodward**｜https://x.com/joshwoodward/status/2130413862252097937
  So amazing team up with all of you!
  └─ 引用 Google Gemini: Introducing styles made by artists with Gemini

Today we’re rolling out artist-created styles in Gemini: a new way to capture and share a distinct visual language. To build the first collection, we pa
- **Josh Woodward**｜https://x.com/joshwoodward/status/2130413153288876277
  Nano Banana 3 x Flow = raw power for creatives

Our best model yet:
+ transparency (top request)
+ object segmentation (my fav)
+ font color, style, control
+ drag-to-move
+ annotate-to-edit
+ visual understanding
  └─ 引用 Google Flow: Nano Banana 3 🍌, our best and most precise image model yet, is now in Google Flow. 

See how our designer @sanchitsawaria walks through his creative workflow using Nano Banana 3 inside our new interac
- **Thibault Sottiaux**｜https://x.com/thsottiaux/status/2130209164953841732
  Someone said "big" on slack, and I agree
- **Peter Yang**｜https://x.com/petergyang/status/2130494815628644565
  Just want to retweet and say Jim is awesome and I loved working with him at Roblox
  └─ 引用 Roblox Creators: Publish with confidence. Draft status lets you iterate, clear moderation checks up front, and go live with only what you want. 

Plus:
🎮 Kids &amp; Select threshold lowered to 100 players
⏱️ Hourly pl
- **Peter Yang**｜https://x.com/petergyang/status/2130488033212596679
  "I rise today to honor the life of Jia Cai Jacky Liang. Jacky came to this country in pursuit of the American dream.

As a chef he worked six days a week for over 11 hours a day to provide for his wife, son, and mom who still does not know of his death.

But Jacky had dreams of his own too. He was preparing to open a food truck, studying English in hopes of one day becoming a US citizen, and looking forward to visiting family in China this December.

Those dreams were shattered by a senseless act of violence which was felt not only by his loved ones and Asian New Yorkers but in diverse communities across the nation who saw themselves in Jacky."

Heartbreaking. Rest in peace Jacky 💔
https://t.co/07KTK8xg0G
  └─ 引用 Fox News: BREAKING: Members of Congress gather on the House floor to honor Jie Cai “Jacky” Liang.

“Jacky came to this country in pursuit of the American dream.”

“As a chef, he worked 6 days a week for over 11
- **Peter Yang**｜https://x.com/petergyang/status/2130426069107019928
  Before AI: Too many meetings, too many docs, not enough shipping.

After AI: Agents and teams shipping nonstop, and many leaders have no idea what's going out the door.
- **Nan Yu**｜https://x.com/thenanyu/status/2130479161462673828
  as agents get smarter, software should get dumber. the biggest test of incumbents is whether they are willing to drop features that were loved by legacy users
- **Amjad Masad**｜https://x.com/amasad/status/2130539216480391326
  Archives from the singularity:
  └─ 引用 Clavicular: Cloudflare is an NSA honeypot.

Fully serious. The internet has moved to encrypted communication... But instead of the other party, with Cloudflare. They couldn't be in a more dream position if they t
- **Amjad Masad**｜https://x.com/amasad/status/2130353443886035236
  The Mechanical Turk https://t.co/L3ww2hKxOM
  └─ 引用 levent: a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude.
1. abc (over number fields, uniform, optimal to first order, Szpiro, …)
2. effective R
- **Amjad Masad**｜https://x.com/amasad/status/2130330124990222784
  “Knuth has paid out checks for $2.56 for every error reported in his books. Uncovering a single rare mistake and receiving one of these payments was a badge of honor for a select group of computer science students. From about May of this year, instead of the usual trickle, Knuth started receiving more and more emails. One had 17 errors attached, another 91 errors. Then over two hundred. He’s had to suspend his bounty, so he can actually work on anything but errors in his own past.”

https://t.co/vfxLvmszdl
- **Guillermo Rauch**｜https://x.com/rauchg/status/2130417230668325326
  The best is yet to come. You’ve heard that before, because of our incredible collective progress over the past 100+ years. What’s different now is just how much faster the best will come.
- **Guillermo Rauch**｜https://x.com/rauchg/status/2130386270778225064
  Jolly release
  └─ 引用 Vercel Developers: fx v0.0.19

• Gemini 4 Neon is now the default model
• fx -r (resume) is 19x faster
• 4 new built-in themes
• Auto updates when idle
• Crashed turns pick up where they stopped
• Multiple bug fixes &am
- **Guillermo Rauch**｜https://x.com/rauchg/status/2130362496536260747
  Kimi mogged Kimi
  └─ 引用 Vercel: Kimi vs Kimi.

Ship fast → https://t.co/h99U0xVvp3 https://t.co/lTicf8sdAO
- **Garry Tan**｜https://x.com/garrytan/status/2130361115351928932
  So simple and so good

PS agent swarms are amazing at building hardware now https://t.co/mbQQomwgO7
- **Garry Tan**｜https://x.com/garrytan/status/2130360804856004849
  My favorite magic word to my agents these days is “skillify”

If I want the agent to do something better, it will remember it in its skill file and just do it like that from now on

In-context learning is the most underrated thing any plain user of AI can use 1000x more https://t.co/0MME6lQC36
- **Garry Tan**｜https://x.com/garrytan/status/2130340826526220606
  Time to lock in

At the dawn of superintelligence it is a true gift to bring these capabilities to government
  └─ 引用 Nathan Lands: So... unexpectedly, I'm moving home from Kyoto to go all in on helping the U.S. government. 🇺🇸

I'm advising @USTechForce to make it the coolest brand in government and attract thousands of engineers 
- **Zara Zhang**｜https://x.com/zarazhangrui/status/2130522797474779252
  Who else is like this: you saved tons of inspirations scattered across Pinterest, Twitter bookmarks, screenshot folder, camera roll, links saved to random Apple Notes…
And when it comes time to actually make something, you can’t find any of it/can’t match them to the right task!
  └─ 引用 Zara Zhang: Looking to talk to friends who
- are heavy Pinterest users; love collecting visual inspirations on pinterest/twitter bookmarks
- are not professional designers
- want to elevate the looks of stuff you
- **Zara Zhang**｜https://x.com/zarazhangrui/status/2130449822192992365
  Looking to talk to friends who
- are heavy Pinterest users; love collecting visual inspirations on pinterest/twitter bookmarks
- are not professional designers
- want to elevate the looks of stuff you create with AI

pls DM me; thanks! (I can share my tips for combining pinterest with AI creation workflows)
- **Zara Zhang**｜https://x.com/zarazhangrui/status/2130206147068223843
  If you create stuff with AI and struggle to make it look not AI slop and struggle to prompt beyond "make it not AI slop", this is for you
  └─ 引用 Zara Zhang: I'm hosting a pop-up cafe in SF next sat! This is for people who want their digital stuff to look good but aren't pro designers. Come give a makeover using a product I've been working on.

No design s
- **Dan Shipper**｜https://x.com/danshipper/status/2130465841376604569
  lfg
  └─ 引用 Anthropic: Astronomers have found thousands of planets around other stars, but only a few dozen large bodies in our solar system beyond Neptune. Using Claude, Nolan Koblischke, a PhD student who studies galaxies
- **Dan Shipper**｜https://x.com/danshipper/status/2130285814655660172
  many such cases https://t.co/Dm54sjA4xe
- **Claude**｜https://x.com/claudeai/status/2130290330486337765
  Set up your QuickBooks account, connect your banks and cards, and bring in your sales from Shopify, PayPal, Stripe, and Square.

Learn more: https://t.co/LQosBtzEiv
- **Claude**｜https://x.com/claudeai/status/2130290328305565878
  With QuickBooks in Claude, you can now categorize your business's transactions, reconcile your accounts, and manage your bills. You review and approve changes before they're saved.

Available on all Claude plans in the US. https://t.co/IdN5oWy7hC
