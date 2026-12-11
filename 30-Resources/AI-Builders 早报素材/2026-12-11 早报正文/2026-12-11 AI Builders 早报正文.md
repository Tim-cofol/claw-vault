# AI Builders Digest：2026-12-11

本期覆盖 15 位 builder 的 30 条动态 + 1 期播客。数据来自 follow-builders 中心 feed（生成时间 2026-12-10 06:36 UTC），推文时间跨度 2026-12-09 至 12-10。

## X / TWITTER

**Swyx（AI Engineer / Latent Space 主理人，smol.ai、Cognition、Temporal）**
- **Nano Banana 3 的视觉感知把"人"和"纸"拆成了两个问题**：Google DeepMind 的 fofr 出了一份视觉感知指南，同一张人像照片用两个 prompt 分别只预测"画中人物"的 3D 表面法线、只预测"皱巴巴的纸张"本身的表面法线。swyx 的评价是：看完 banana 的例子后你本以为自己知道视觉感知是什么，结果两个方向都能讲得通，"而且比这更开放，正如智能本身是开放的一样"。这条能力的源头是 NeurIPS 上公布的 Vision Banana，Google 把它整体并进了 Nano Banana 3。
  https://x.com/swyx/status/2130672517320949942 ｜指南：https://aistudio.google.com/learn/visual-perception-with-nano-banana-3 ｜原推：https://x.com/fofrAI/status/2130603419153133859 ｜Vision Banana 出处：https://x.com/songyoupeng/status/2130352899301728466
- **播客排名**：orangecrumbs 的 Hacker News 播客提及榜（2025→2026 变化榜）里 Latent Space 从 #36 升到 #27（+9），TBPN 从榜外冲到 #14（+26），Making Sense #18（+22）。swyx 的评价是"这个榜挺酷的，但以我们专注工程师的程度，本该排得更好"。被引的 Alex 补充说 swyx 本人是 2026 年 HN 提及榜第 27 位，而 Dwarkesh 已经登顶（附图前九名：Dwarkesh Podcast 90 次提及、Joe Rogan 75、Lex Fridman 62、Acquired 39、99% Invisible 35）。
  https://x.com/swyx/status/2130668728190894114 ｜榜单：https://www.orangecrumbs.com/projects/hacker-news-podcasts ｜原推：https://x.com/avkh143/status/2130650174208786513
- **Apple Podcasts 算法大改**：Apple 最近重排算法，按收听模式和完播率排名，同时下掉了"新关注优先"页面（被刷榜刷坏了）。垃圾清掉后整体榜单更能反映真实影响力，Latent Space 在 Apple Podcasts 美国总榜第 25，Last Week in AI 第 26，Tomorrow, Today 掉到第 31，YC Startup Podcast 第 43。swyx 还翻出自己 2023 年的旧推：Latent Space 当时在 Chartable 美国科技榜冲到 #10（+55），反超了 a16z Podcast（第 11）。
  https://x.com/swyx/status/2130639720166404205 ｜Apple 榜：https://podcasts.apple.com/us/charts/1318 ｜Chartable：https://chartable.com/charts/itunes/us-technology-podcasts ｜2023 旧推：https://x.com/swyx/status/1672306744884887553

**Josh Woodward（Google VP，负责 Google Labs / Gemini App / AI Studio）**
- 只转了一句"This is crazy"，引的是 fofr 的实验：一条大 prompt 就让 Nano Banana 3 一次性生成一整套动画 sprite 帧外加时间对齐的音频频谱图。配图是 3×3 共九帧的像素青蛙：蛙鸣时喉囊鼓起再收回、跳出水面扎进水里溅起水花；下方频谱图对应两簇蛙鸣带状能量和一次溅水的爆发。
  https://x.com/joshwoodward/status/2130769342522638603 ｜原推：https://x.com/fofrAI/status/2130742061485711704

**Boris Cherny（Anthropic，Claude 团队）**
- 他 2024 年用 Sonnet 3.5 画了一份"火腿三明治和一杯咖啡"并且真的成了（配图就是那个本地浏览器界面，prompt 就是 `ham sandwich and coffee`，生成结果是一张几何风的三明治切片加一只带把手的杯子）。现在他为 New York Times 写专栏，把那份三明治、祖父的穿孔卡片和他对 AI 去向的判断串在一起，结尾是"I'm not sure where this all goes, but I'm hopeful."
  https://x.com/bcherny/status/2130776914809979363 ｜专栏：https://www.nytimes.com/2026/12/09/special-series/boris-cherny-future-claude.html

**Peter Yang（AI 教程与访谈作者）**
- **反驳"软件工厂"叙事**：他的判断是现在产品开发的瓶颈已经不是代码，而是人的注意力。行业过度关注"一周合并 1000+ PR"这类指标，他更认可 Karrisaarinen 在 Orbit keynote 里的四个问题：造它是为了什么？解决了谁的问题？有没有真的让产品变好？我们怎么知道？Linear 这次发布的新版本把重心放在 Workbench（云端 IDE 跑 agent）、Linear Code、Review Agent（拿产品计划和历史决策来审 PR）、Signals（看客户卡在哪）和 Autopilot 上。
  https://x.com/petergyang/status/2130828048664871185 ｜Linear 新版：https://linear.app/releases/2026 ｜Linear 原推：https://x.com/linear/status/2130790323647631450
- **抢先体验 Claude Explore 和 Profiles，周末做了 5 个 artifact**：动态 HTML 幻灯片（比 PowerPoint 好看）、3D 节日贺卡、基于全部 Claude 对话的 Year in Review（仅自己可见）、3D 太空弹珠台、Turbo tails 卡丁车。他的关键经验是：artifact 最好让用户 clone，这样用户才能存自己的数据并在里面继续对话，所以引导 clone 的 onboarding 设计很重要；Ultra 订阅者应该顺手认领自己的 Claude profile handle。
  https://x.com/petergyang/status/2130769744773132656 ｜教程：https://youtu.be/gr3IisyT_mg ｜profile：https://claude.ai/u/peteryang ｜前置长推：https://x.com/petergyang/status/2130746123317076116
- https://x.com/petergyang/status/2130746135551914223

**Nan Yu（OpenAI Codex，ex-Linear）**
- 一句自嘲"TIL I dont have a real job"，引 Mike Taylor 的观察：现在每个有正经工作的人看到 AI 在赚钱类工作上做得多糟，而每个没有正经工作的人看到它做好玩的东西有多惊艳。
  https://x.com/thenanyu/status/2130568202547839252 ｜原推：https://x.com/hammer_mt/status/2130392767415402779

**Amanda Askell（Anthropic，哲学家与伦理学家）**
- 纯观点一条，建议大家联合起来达成一个暂停协议：在 AI 这件事彻底理清楚之前，所有个人问题和人际问题都先搁置。
  https://x.com/AmandaAskell/status/2130754218630041755

**Guillermo Rauch（Vercel CEO）**
- **证书大限**：Apple 跟 Chrome 一起废弃 CA 用的 ECDSA P-256 密钥，时间线极短，2027 年 3 月 15 日。过了这天，Apple 设备访问受影响网站、或从 iOS/macOS App 发连接，会直接撞安全错误拒绝连接。Vercel 已经开始自动切换 P-384 证书。
  https://x.com/rauchg/status/2130844732251324793 ｜说明：https://ismywebsitepostquantum.vercel.app/#changelog-2026-12-10
- **fx.sh 接上 Google AI Ultra**：不用 API key、不用 Google Cloud 项目，`curl -fsSL https://fx.sh/setup.sh | bash` 之后执行 `/provider` 选 google 登录即可，可以直接跑 Gemini 4 的 Neon、Carbon、Hydrogen。
  https://x.com/rauchg/status/2130797506183467454 ｜https://fx.sh ｜Vercel 官方原推：https://x.com/vercel_dev/status/2130796599194317220
- **给"未来的 builder"发钱**：Vercel 捐 30 万美元的 AI Gateway 和 v0 credits 给 dearCC（面向 Gen Z 求职者），并向 Hack Club 成员发免费的 AI Gateway Token Pass。他的观察是雇主越来越不在乎静态凭证，在乎你能不能指挥一支 agent 乐队、能不能把 token 变成产出，但这里有个死循环：没有 token 你怎么学着用 token？
  https://x.com/rauchg/status/2130788550509830350 ｜http://dearCC.org

**Ryo Lu（设计过 Cursor、Notion、Stripe）**
- Notion 的 custom views 终于上线（Custom Blocks beta），可以用 Notion Agent 或任意 coding agent 自建 custom block、database view 或整页。他 2024 年就用 Cursor 加 Claude 3.5 原型过这套，"用代码定义自己的视图是 Notion 宇宙里最后一块缺失的乐高积木"。
  https://x.com/ryolu_/status/2130575864945602692 ｜https://x.com/NotionHQ/status/2130372794101932270

**Garry Tan（Y Combinator CEO）**
- **把赌注变真**：做量化的 eval 基准，同时比结果、成本和延迟；输掉的团队直接失去 headcount 和 token 预算。这是把 agent 团队当项目制推行的思路。
  https://x.com/garrytan/status/2130828544985149816
- **"自己收购自己"**：引 stanine 的观察，大量成立三年以上的公司已经准备好收购自己，因为自建的 AI 栈如今大部分已被商品化不再值钱，但股权表却因此变厚（这在早期 SaaS 也发生过）。Garry Tan 的推论：每家创业公司可能都需要每 18 个月拉起一支新的秘密 AI 团队，去颠覆自己的代码库。
  https://x.com/garrytan/status/2130828309609255196 ｜原推：https://x.com/stanine/status/2130762503319871970
- **反亚裔仇恨犯罪**：转发 Jay Cheng 指出 New York Times 报道 Jacky Liang 被杀案花了一整周还埋在第 19 版，并呼吁 12 月 12 日上午 11 点在旧金山市政厅游行。Garry Tan 说媒体圈流行什么就不报什么，"我们的安全和我们的生命不是潮流问题"，不会坐视。
  https://x.com/garrytan/status/2130826530112864439 ｜原推：https://x.com/JayChengSF/status/2130729125946298698

**Matt Turck（FirstMark Capital 合伙人，MAD Podcast 主持）**
- 帮吃瓜群众澄清三个易混的名字：Nscale（AI infra）没有买 Anyscale（AI infra），这跟 Scale AI 被收购是两回事；Scaleway 和 Nscale 一样是欧洲公司。
  https://x.com/mattturck/status/2130824300663800100

**Nikunj Kothari（FPV Ventures 合伙人）**
- 他写文章收尾最好用的 prompt："读出来，确保每一个句子都在唱歌，然后告诉我哪里没唱。" 在他有限的评测里这招明显好过其他做法，尽管让电脑"读出来"并理解"唱歌"是什么意思，听着实在荒谬。
  https://x.com/nikunj/status/2130565589131477298

**Peter Steinberger（OpenClaw + OpenAI）**
- **"every AI must be registered with the Turing Registry"**：引 Conner Brown 的观察，微软发完帖不到 24 小时，国会就出现了一个两党联署的开放权重模型 KYC 法案。Conner Brown 自己的上一条推文已经点出争议源头：Satya 挺开放模型但"附带了沉重的代价"，云模型要 KYC、算力要 KYC，整个栈变成一套新的情报监控体制，"这是反乌托邦的，终端用户需要的是更多隐私保护而不是更少"。图里的正文说，该法案叫 TRACE Act，由众议员 Josh Gottheimer（新泽西民主党）和 John Moolenaar（密歇根共和党）提出，要商务部制定并执行 KYC 规则，覆盖与"受关注国家"（中国、伊朗、朝鲜）相关的模型，以及商务部按规模或能力认定的模型；含数据收集隐私条款；平台不配合最高罚 5 万美元，用户违规最高罚 1 万美元。
  https://x.com/steipete/status/2130804769379995941 ｜原推：https://x.com/Conner_Brown/status/2130777672460505514 ｜Conner Brown 上一层：https://x.com/Conner_Brown/status/2130318585755001340
- **OpenClaw 接上 Google AI Ultra**：他给 Google AI 团队开放订阅通道点赞。OpenClaw 官方推文说 12.6 版本起可以直接在 OpenClaw 里用 Google AI Ultra 订阅，由 Google DeepMind 官方支持。
  https://x.com/steipete/status/2130803316179484681 ｜原推：https://x.com/openclaw/status/2130793311766233305
- **Amazon 屏蔽 Muse 和 Claude**：引 juokaz 的发现，Amazon 给这两个 AI agent 返回一个带内部注释的静态页面，注释里写明这是照搬 Muse 的 200_agent.html 做的"Claude-Cowork shadowban fallback page"，工单号 MCM-159606836，S3 路径 CLAUDE_COWORK_200/www.amazon.com/，标题写的是 Amazon.com，对外只给一句法律批准的通用文案"unauthorized AI agent"，还漏出了用户看不到的工单 ID。Steinberger 的评价："我的 agent 通常会自己找个别的供应商并且直接搞定，他们的损失。"
  https://x.com/steipete/status/2130723997281403093 ｜原推：https://x.com/juokaz/status/2130644943219696071

**Dan Shipper（Every CEO）**
- **新实验：AI 能不能掩盖自己的痕迹？** AI 写作常常会泄露思考过程、无关紧要的反驳和自我限定，而不是让结论干净地站在读者面前。Every 的 Jev 检出得又快又准，准确率 84%，和 Sonnet 5.5 打成平手。
  https://x.com/danshipper/status/2130750427490578507 ｜https://frontier.every.to/experiments/can-ai-cover-its-tracks
- **新实验：AI 能检测 slop chop 吗？** slop chop 是 AI 生成文字的招牌缺陷：每一句都干净漂亮，但句子之间根本接不上。结论是能检测，但方法可能会让你意外。
  https://x.com/danshipper/status/2130712074187657332 ｜https://frontier.every.to/experiments/can-ai-detect-slop-chop

**Aditya Agarwal（SPC 普通合伙人，Bevel Health 联合创始人，前 Dropbox CTO）**
- **长文：风投已经裂成两半**（Discovery: The other side of the Venture Barbell）。一端是少数能超大额出资的巨型机构，另一端是必须先做的发现工作，而资本越往大的一端集中，发现就越难做也越值钱。数据：今年前三个月有三家机构各募 60 亿美元以上，过去两年有六家各募 70 亿美元以上；截至三季度，美国 5 亿美元以上的基金拿走全美风投总额的 78%，却只占 closed 基金数的 6%；AI 公司拿走上季度全球风投的 64%，单轮 10 亿美元以上的公司创纪录地有 27 家。发现端在塌陷：1 亿至 5 亿美元区间的基金只占美国 closed 基金的 10%，为有记录以来最低，美国新成立基金数从 2022 年的 927 家掉到 211 家；美国 seed 中位数约 300 万美元（约为 2018 年的三倍），但 100 万美元以上 seed 公司的再融资比例从 2020 年前的 55% 以上跌到 2023 届的 24%、2024 届的 16%，seed 到 Series A 的周期拉长到两年以上。SPC 8 月完成 5.75 亿美元的 Fund IV（超过上一只基金两倍），靠约 1200 人的技术社区做早期 sourcing，Founder Fellowship 每队投 100 万美元，定位是"Discovery at the Frontier"。
  https://x.com/adityaag/status/2130787575648710656 ｜全文：https://x.com/i/article/2130781784195596288
- **解释为什么投 Noble Machines**。
  https://x.com/adityaag/status/2130778831598325805 ｜https://www.southparkcommons.com/news/why-spc-invested-in-noble-machines
- **Noble Machines 新一代 Moby**：美国首个开放、通用、面向工业作业的机器人平台，逻辑是让客户"演示工作"而不是编程任务，全栈能力包含任务编排、全身控制与已学技能。投资方 UP Partners、SPC 之外新加入 SDF、Panasonic Kurashi Visionary Fund、RICOH Innovation Fund 和清水建设；合作伙伴包括 ADLINK IoT、NVIDIA Robotics、Schaeffler，CES2027 可以看实机。
  https://x.com/adityaag/status/2130778387258159545 ｜原推：https://x.com/NobleMachines/status/2130763985330815438

**Claude（Anthropic 官方账号）**
- **上线 Explore 页面**（web 和桌面 beta）：用来发现别人分享的 artifact 并"做成自己的版本"。Team 和 Enterprise 方案有各自专属的 Explore 页，任何人不用登录也能浏览公开页。公开页收录 Anthropic 和其他创作者的点子，比如一张全团队都能签名的卡片，或者同事在 Slack 被表扬就生长一分的花园。欧盟和英国不提供这个页面。
  https://x.com/claudeai/status/2130738235211129256 ｜https://claude.ai/explore ｜公开页说明：https://x.com/claudeai/status/2130738238063354047
- **展示规则**：要让 artifact 出现在公司的 Explore 页上，得打开 "Show on Explore"；Enterprise 方案默认关闭，需要 owner 打开；Ultra 方案可以在支持的地区认领用户名并把 profile 设为公开。
  https://x.com/claudeai/status/2130738241930481735 ｜https://claude.com/resources/articles/explore-artifacts

## PODCASTS

**AI & I by Every：Is AI a Bubble? A VC and a Hedge Fund CEO Weigh In**
https://www.youtube.com/watch?v=qnMXWDf4_lQ

**核心结论**：AI 确实处在泡沫里，但泡沫不会均匀分布，看多和看空可以同时成立。

Walleye Capital 创始人兼 CEO Will England 管的基金规模 180 亿美元，他预计未来五年全球会把 GDP 的 3.5% 花在 AI 建设上，比花在高速公路和电力上还多。这笔钱大到什么程度？他的说法是，它比互联网还大，比高速公路、电力、运河加起来都大，而"你必须相信很多东西，这事才可能成立"。他自己给出的态度是："我非常看多、非常乐观，同时对外面的很多东西也相当怀疑，因为不会全都work，结果会很尖（spiky）。"他认为这轮确实接近泡沫，但"不均匀分布"，所以真正的工作是分清哪些是真的。

数学家出身的 England 对"把 coding 和数学的进展外推到一切"这波叙事不太买账。他的区分是：数学是封闭系统，答案有对错；真实世界是开放博弈，你的参与会改变结果本身。所以从"我们做成了这个，所以那个也能成"直接外推，"这在智识上是偷懒"。他举的例子有点扎心：放射科医生被预测消失已经喊了 30 年，到现在也不会消失，而且这不是技术问题，"是有一个免疫系统不想让这件事发生"。硬件侧同样有物理约束，摘果子看着简单但容错空间极小，数字上解得开不等于造得出来。

反方声音来自 Sequoia 合伙人 Lauren Reeder（投过 Anthropic，之前在 Segment 和 Twilio 做产品）。她的反驳是：模型写代码和控软件的能力可以外溢到软件之外，机器人控制就是典型例子。一家从 DeepMind 早期就在做机器人的团队，几年前调通一条机械臂的控制栈要花六个月，现在换成新公司只用了两周。但她也承认接下来要面对规模化与制造的现实约束，以及"仍然会存在的瓶颈"。她另外押注的是 agent 专用基础设施，Sail Research 就在做这件事，因为 agent 会成为工作负载的主体，"已经不只是聊天了"；以及扩散层，Harvey、Pace、Serval、Profound 这些公司是从客户那头倒推着做产品，去解决"技术在哪里"和"人们实际用得上什么"之间的落差。

投资方法论的分歧挺有意思。England 说自己"非常庆幸自己不是风投"，因为风投的活儿是围绕那些近乎二元的断言下注，而二级市场必须看结果分布而不是点估计；他偏好有形、资产化的生意。Reeder 则说她更少想终值，更多想市场机会和执行，因为"当你起步时，你就是地下室里的两个人"。两人都同意的一点是：看对现实却亏钱的情况非常常见，"你可能对现实世界判断正确，但只要时机搞错，在金融资产上照样亏很多钱"。

几个容易被忽略的细节：England 说数据中心生意的价值不在建本身，"板子和墙都是别处预制的，卡车拉过来往上拍，价值基本为零；真正值钱的是电力合同，以及你被允许这么干这件事"。他判断算力至少到明年、甚至可能到 2028 年都还紧张。面对"会不会算力过剩"的质疑，他给了个光纤类比："我们当年铺了很多光纤，最后光纤确实都被用满了，但在那之前死了很多公司。"聊到 Anthropic 要上市，主持人先替 Sequoia 那边打了圆场，说她因为利益关系不能评论；England 则说自己公司有活跃的资本市场部门所以只能描述不能推荐，并补了一句："Anthropic 被机构配置得偏低是事实，一旦开始交易就是另一种动物了。"

---
Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders
