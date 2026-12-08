AI Builders Digest · 2026 年 12 月 8 日

X / TWITTER

**Swyx（Latent Space 主编、smol.ai）**

在 NeurIPS 2026 的 AI Engineer Sydney 上做了主题演讲《The Case for AI Systems Engineering》，并同步放出长文版。他的不满很直接：AI 工程圈子的公共讨论已经退化成"软件已解决""品味是瓶颈""试试我的 skill""我们出了新模型"这类口号，而真实工程是找约束、破约束。他借 Amdahl 定律和 Goldratt 的《目标》提出四个 bound：intelligence-bound（模型不够聪明）、efficiency-bound（太贵）、context-bound（该拿的上下文拿不到）、throughput-bound（算力或限流不够）；再用 Meadows 的杠杆点解释为什么把 agent 的运行日志放到决策现场，比调 prompt 更有效。文中他引用了 Satya 的那个问题：如果 AI 真让人这么高产，为什么我们还没都发财？

- 演讲直播：https://www.youtube.com/watch?v=foA3Iio0Uzs
- 长文：https://latent.space/p/aisys/
- 推文：https://x.com/swyx/status/2129719320594812968
- 另外他把一条中文长评（正面质疑"软件已解决""品味是瓶颈"这类口号，并指出可靠性不是靠多丢几个 agent 就能换来的）转了出来，只回了一个词 "chinese"：https://x.com/swyx/status/2129799456371687777

**Peter Yang（AI 教程作者）**

他在播客里追问 Spawn 创始人 Jacob：每月 300 万美元的 token 支出，ROI 怎么办？回答比预期更反直觉。他们逐个 token 追踪 ROI，这是人力劳动做不到的；但真正担心的是"花得太少"的机会成本，保守一点就可能做不快 iOS，或者第一个超人类的 AI 游戏就不是建在 Spawn 上。背景数据：10 人团队，月度 token 支出 310 万美元，agent 群一个月交付 7 万多个 PR，agent 可以不经人类审批直接上线。

- 推文：https://x.com/petergyang/status/2129742732054921540
- 完整访谈：https://youtu.be/LD0UjRTQSEk

**Amjad Masad（Replit CEO）**

Anything 关停 AI app builder 并把用户推向 Replit，他出面致谢并接人："Respect to the Anything team for what they built and thank you for entrusting us with your users."（Anything 一年多前刚以 1 亿美元估值融资 1100 万美元；编辑器 12 月 11 日关闭，托管服务 2027 年 1 月 4 日下线，未导出的项目 3 月 4 日删除。）

另一条他转的是 Replit Monitoring agent 的实际告警截图：线上项目 FiveStudy 的 p95 延迟 296200ms 远超 3000ms 阈值，告警从 high 升到 critical，并提示用 Agent 定位根因。这是他所说的"自我改进软件"的一部分。

- 推文：https://x.com/amasad/status/2129772254515143085
- 推文：https://x.com/amasad/status/2129777539749122390

**Guillermo Rauch（Vercel CEO）**

"本地 vs 远程 agent 是个伪命题"，Vercel Board 就是答案：一个 harness 与模型都无关、可以自带订阅的共享任务板，帮 agent 在本地、云端和混合环境之间协调工作。他的判断是，永远不会有唯一的 agent、唯一的模型或唯一的工厂。

更激进的一条拿到 4000 多赞：超级智能 agent 的扩散会制造压倒性的富余，把人的时间释放出来，人们可以回到养大家庭、回到尊重生命、回到和所爱之人相处。

- 推文：https://x.com/rauchg/status/2129681590657888542
- 推文：https://x.com/rauchg/status/2129643931940147708
- Vercel Board 发布文：https://vercel.com/blog/introducing-vercel-board

**Aaron Levie（Box CEO）**

他指出当下最大的机会在 AI 的"实现层"：几乎每家企业都需要有人帮它落地 agent、重构流程、并跟上持续更新的模型能力。大多数组织还把 AI 当成"你跟它聊天的工具"，而不是"帮你自动化工作的系统"，这两种实现路径差别极大，稀缺的是既懂技术又懂流程的人。他还点出一个被忽略的运维现实：AI 进步太快，你得反复回去重试那些以前失败的做法，还要不断重做那些本来能跑的东西，而大企业往往比个人更难跟上。

- 推文：https://x.com/levie/status/2129770794431746428

**Garry Tan（YC CEO）**

他用一张旧金山公立高中"数学水平 vs UC Berkeley 录取率"的对照图讲"美德信号与坏结果"：Lowell 数学 87.3% 排第一，伯克利录取率只有 11.6%；Mission 数学只有 14.7%，录取率却高达 44.7%（34/76）；数学 0% 的 Downtown 和 John O'Connell 并列垫底。他的落点是"改革加州大学系统"。

另一条他引用播客谈"吃下红药"：在微软做到 59 级 PM，在 Palantir 跟 Peter Thiel 做事时看穿了矩阵但仍在矩阵里，直到 YC 才真正跳出来，因为做创始人能直接接触市场和客户，客户不必非用你的东西。

- 推文：https://x.com/garrytan/status/2129650315402289607
- 推文：https://x.com/garrytan/status/2129646148705276412

**Matt Turck（FirstMark 合伙人、MAD Podcast 主持人）**

一句话配一段黑白动画：满屏人海里只有一个站着的人，标题是"VC 活动上的非 AI 创始人"。

- 推文：https://x.com/mattturck/status/2129641116244775281

**Zara Zhang（Builder）**

她对 AI 视频的用法很克制：不需要 AI 去"生成"，生成出来太假；她只要"增强"，头发状态不好就修头发，没有专业环境就把灯光和背景弄好看。而且不要 avatar，"我还是要做我自己"。

- 推文：https://x.com/zarazhangrui/status/2129636669037199598

**Nikunj Kothari（FPV Ventures 合伙人）**

他重做了 Nock：把 deck 或 memo 丢进去，拿到"像人一样"的反馈，完全跑在本地。做法是让 Neon、Astra、Fable 三个模型持续互相否定对方的输出，再用他自己的判断打分。过去两周他评了大量输出，先发给 6 位创始人的早期反馈是正面的，他也明说"还远远谈不上完美"。

另一条是给 builder 的话：对抗任何精神不稳定最好的解药，就是每天持续构建。他描述的循环是：新模型带着夸张的 benchmark 出来，你以为要完了；上手后发现"还有很多形态它做不了"；继续做继续卖；用户持续需要帮助，你持续产出。前提是野心要高，且每 3 到 6 个月要重估一次路线图，而这对很多人来说很难受。

- 推文：https://x.com/nikunj/status/2129725398141542786
- 推文：https://x.com/nikunj/status/2129637345133732263
- Nock：https://github.com/kothari-nikunj/nock

**Sam Altman（OpenAI CEO）**

他给 Plus 订阅用户的建议是：让 Dot 去找省钱路子（取消用不上的订阅、找可申请的退款、谈更低的费率），"你大概率能省出比 ChatGPT 订阅费更多的钱"。OpenAI 总裁 Greg Brockman 也转发附议。

- 推文：https://x.com/sama/status/2129644484980085159

PODCASTS

**Latent Space | NeurIPS 2026 Preview: alphaXiv's Top 100 Papers of 2026**（视频实际标题：The 2026 AI Reading List for Engineers — From Recursive Language Models to DeepSeek）

https://www.youtube.com/watch?v=w-qJVSKI0zk

一句话结论：今年真正值得读的不是"新模型又刷榜了"，而是"在模型能力被前沿实验室锁死之后，学术界把算力省下来还能做什么"。

alphaXiv 的三位联合创始人 Rehaan Ahmad、Lino Le Van、Daniel Kim 在 NeurIPS 2026 悉尼开会前公布了年度 Top 100 论文，主持人是 swyx 和 alphaXiv 的 Vibhu Sapra。背景是论文量的爆炸：十年涨了 16.7 倍，仅 10 月单月 arXiv 就约 4 万篇，NeurIPS 现场 3 万人。选法是先按 alphaXiv 站内阅读量排出初始名单，再请领域内研究者过滤掉灌水论文、补上被阅读量埋掉的好论文。名单分十个主题：agents 与可靠性、推理与后训练、推理系统、架构、可解释性与安全、评测、开放模型、diffusion 与 flow 模型、机器人与世界模型。

最重要的结构性判断是学术重心的迁移。Rehaan 说得很直白："你没法进来就说'我有个新的后训练配方，在 terminal bench 上直接杀'，那太贵了，跑不起。" 于是今年的高价值论文分两类，一类是解释"为什么会这样"的分析型论文（为什么 SFT 有效、为什么 RL 有效），一类是不需要巨额算力就能验证的方法论论文。四篇必读是：Rehaan 选的 Finetuning with Sampling，Lino 选的 LeJEPA，Daniel 和 swyx 都选的 Recursive Language Models，以及 Vibhu 选的 Xiaomi MiMo-V2.6。

RLM（Recursive Language Models）的思路是给模型一个 REPL，让它写代码去翻自己的 context，从而处理超长输入并扩展 test-time compute，agent 可以再派生子 agent、嵌套子 agent。它已经外溢到别处：Prime Intellect 的 Prime Agent、以及 Anthropic 讲动态工作流的那篇博客，都明确受其启发。

后训练与持续学习这一段最有信息量。on-policy self-distillation 今年年初被大量后训练公司吹成"持续学习的银弹"，说 AI 产品只要有客户数据就能靠数据飞轮持续改进并超过前沿模型。现实是它没有银弹：学会新任务就会忘掉旧任务，两者只能互相换。Denser ≠ Better 那篇论文直接给出了边界。根本原因在教师侧：用一个已经会推理的模型去学生成数学解，它会把中间的回溯和犹豫全部跳过，走捷径，落进局部最优。不过这条路便宜，几小时 GPU 就能跑数学实验，是很好的入门研究题目。

Fine-tuning with Sampling 是 Rehaan 押注的第三条路，介于 SFT 和 RL 之间：让基础模型用自己的话重写专家解答，用 Monte Carlo 采样生成一批轨迹，再对这些轨迹做 SFT。成本远低于 RL，又比纯 SFT 更贴模型自己的表达方式。

预训练这边有回潮信号：OpenAI 公布的 base model perplexity 曲线在 2026 年重新抬头，"预训练收益已经见底"的说法被推翻。

推理与 kernel 是今年变化最大的方向。HawkEye 显示，2026 年是 agent 真的能写出好 kernel 的第一年（去年不行）；OpenAI 把消费端价格砍掉约 80%，理由是模型已经能自己重写推理栈；diffusion 在这里也找到了位置，DFlash 和 DSpark 让 diffusion 当 drafter 来加速自回归解码。

架构上没有全局通吃解。Loop transformer 在降困惑度上不如老老实实堆 n 层不同参数，但在推理任务和省显存上有优势。DeepSeek-V4.1-Flash 被认为该改名叫 V5，因为它彻底换了架构：因果编码器-解码器、KV cache 强压缩、n-gram 机制。

可解释性那一段的反例很值得看。Dead Salmon 论文发现，在随机初始化的 BERT 上跑稀疏自编码器也能拿到"高于随机"的结果，暗示很多 interpretability 发现可能是方法本身的产物而非模型的性质，这跟那个著名的"死鲑鱼"fMRI 研究是同一个道理。Stealing reasoning traces 那篇则直接逼 Anthropic 改了缓存策略，因为跨模型家族能读出 API 里携带的历史消息，甚至泄出过 API key。Mind Viruses 展示恶意 prompt 在共享记忆的多 agent 之间自我传播，Hugging Face 的多 agent 事故是现实回声。

机器人与世界模型那边，π₀.₇ 让不少机器人博士生改变了先验：模型足够通用的话，人就不必再提供示范数据。Fast-WAM 的发现更漂亮，把视频预测和动作预测一起训练，动作成功率从大约 10% 拉了上来，而且推理时可以直接跳过视频生成。折叠毛巾的时候，你不用先想象毛巾。

工具层面，alphaXiv 放出了 OpenResearch 这个研究 harness（面向超长周期、上下文很大的研究任务）和《The Society of AI Scientists》（讨论不同机构的 agent 如何协作解题）。Lino 已经用 auto research 在 JPEG XL 编码速度上做出 5% 到 10% 的提升，并往上游提 PR。

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders
