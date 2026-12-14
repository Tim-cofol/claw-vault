AI Builders Digest — 2026-12-13

## X / TWITTER

**Swyx（AI Engineer，Latent Space 主理人）**
他上线了一个新的 AI tracker 工具，同时给出一个判断：slop 从来都存在，真正的游戏是在噪声里找到信号。回复别人的 AI 内容评测时，他没有跟着骂质量差，而是把注意力放在筛选能力上。
https://x.com/swyx/status/2131522834652692482
https://x.com/swyx/status/2131621015105294557

**Thibault Sottiaux（OpenAI，Codex & ChatGPT）**
他实测了 GPT-6.3 Astra 对时间约束的响应能力：模型能区分「快点，两分钟内要」和「不急，可以花 20 分钟，做精致点」这两类请求，并据此调整输出。
另一条偏运营侧：Astra 的使用量是 6.3 系列的 3 倍，所以 reset 的力度也是 3 倍。OpenAI 在 12 月 11 日迎来 11 岁生日（推文发于 11:11），本轮 reset 在美西时间晚 8 点前落地。
https://x.com/thsottiaux/status/2131634402371518654
https://x.com/thsottiaux/status/2131494304573215049

**Peter Yang（AI 教程与访谈博主）**
他拿 GPT-6.3 Astra 做了个硬测试：直接喂 GTA 6 预告片，用 threeJS 和 Blender 复刻 4 个场景，给了 5 轮修改机会，结论是「还行，但低于预期」。
更值得记的是他的追问：99% 的 AI 生成物最后都变不成真正能玩的游戏，为什么没人把它发到 App Store 或 Steam 上认真打磨？这是 demo 时代的老问题。
https://x.com/petergyang/status/2131582821026369825
https://x.com/petergyang/status/2131563954426290339

**Nan Yu（OpenAI Codex，前 Linear）**
他的观点：模型已经好到，单机软件的最高效分发方式变成「发一份足够完整的 spec，让对方本地的 codex 直接给他构建」。软件不再是零件拼装、永远严丝合缝的桶，而是真正可塑的东西。
https://x.com/thenanyu/status/2131499527731589212

**Madhu Guru（Meta AI 高级总监）**
一条被广泛转发的「2026 年怎么写文档」段子。Based 版本：先把想法倒给 AI，开一堆并行 agent，反复挑刺，三天 50 版之后放弃自己写，然后告诉别人是 agent 干的重活。Cringe 版本：打开空白文档，写每一个字，一天写完，然后被人叫 boomer。
https://x.com/realmadhuguru/status/2131527015643902347

**Google Labs**
Project Genie 现在对所有人开放，不需要订阅或邀请：登录后可以直接进实时场次，和其他人一起在过程中引导事件走向。Google AI Ultra 订阅者则可以挑选直播应用，自己开播。
https://x.com/GoogleLabs/status/2131529602875174973

**Amjad Masad（Replit CEO）**
他表示 Replit 一直在帮客户找「最便宜的好 token」。更具体的一条：一个机器学习项目卡在平台期，前三代模型都没有进展，6.3 Astra 终于把它推过去了。
https://x.com/amasad/status/2131551171441827898
https://x.com/amasad/status/2131534965041205721

**Guillermo Rauch（Vercel CEO）**
他用 Vercel Store 做了一个基于 NVIDIA 与大连理工团队 NeDO（Neural Deformable Optimizer）的 demo，并点名表扬 Anka He Chen 的开源研究：不仅「解决」了布料物理问题，还在浏览器里跑得很顺。
另一条更实在：Vercel 自己的发布速度在肉眼可见地加快，而且用 Vercel 造 Vercel 会越来越快。他顺手翻了旧账，当年的质疑者现在有 Pepperidge Farm 帮他们记着。
https://x.com/rauchg/status/2131560563985756662
https://x.com/rauchg/status/2131440812827525386

**Alex Albert（Anthropic 研究员）**
Anthropic 开了自己的播客，他受邀主持，正在向社区征集想问 Anthropic 团队的问题（可以语音留言，可能上节目），头几期已经上线各平台。
https://x.com/alexalbert__/status/2131429731061146017

**Aaron Levie（Box CEO）**
两条长文，信息密度很高。
第一条讲 agent 产品经理这个岗位的活儿正在怎么变：每过一个季度，你要拆掉越来越多当初为「让 agent 能跑起来」而造的护栏，同时把 agent 可以安全施展的周边系统越铺越大。模型强到能自己保持轨道、能想出你没法用规则描述的解法之后，精确的工作流反而成了阻力。现在的工作重心是划定 agent 能安全接手的能力边界，提供 sandbox、更宽的工具权限，再用 evals 持续爬坡。终点状态可能是让模型处理几乎所有事，人的活儿转为定义领域和 UX，以及安全、算力、数据访问、工具这些地基。
第二条关于 GPT-6.3 Astra：他不认为这只是「软件工程任务上的进步」，而是凡是跟 coding 相邻的领域都会跟着大提速，因为 agent 能操作电脑、能调用任何工具、能写代码解决问题，自动化边界会外溢到设计、网络安全、制造、生命科学、建筑这些方向。
https://x.com/levie/status/2131605029044044078
https://x.com/levie/status/2131487204321202420

**Garry Tan（Y Combinator 总裁兼 CEO）**
他说 Capy Captains 改变了他对自己那套 software factory 的理解，基本可以算是 agentic coding 方向上的 SOTA。
另一条是政策立场：通用技术应该防住被垄断俘获，这对每个美国人都是好事。
https://x.com/garrytan/status/2131598959835853265
https://x.com/garrytan/status/2131531718616400305

**Zara Zhang（Builder，follow-builders 作者）**
她分享了个人网站的新版探索，并给出一个更本质的判断：AI 正在把所有人拉向同质化，人需要更好的方式来表达自己的个性和品味。
https://x.com/zarazhangrui/status/2131493777907003718

**Nikunj Kothari（FPV Ventures 合伙人）**
他给 OpenAI 提了一个所有重度用户都会遇到的问题：模型选择器现在到底默认什么、latest 是什么、6.3 Astra 又是什么，连他这种每天玩模型三小时以上的人都搞不清该怎么选。
https://x.com/nikunj/status/2131605451796275568

**Peter Steinberger（OpenClaw / OpenAI）**
一句话结论：persistent reasoning 比 /goal 好用。
https://x.com/steipete/status/2131510053069087090

**Dan Shipper（Every CEO）**
他对比了 Astra 6.3 与其他前沿模型的写作风格，结论是 Astra 的表达更口语、更亲近，更常用「你」，也更愿意谈具体事物。配合他画的那张换行图能看到：Astra 的句子更短、回答更直接，这种简洁既是它的强项也是短板。他顺带解释了人们为什么喜欢 Neon：它的形态就是新鲜的。
https://x.com/danshipper/status/2131471281119977977
https://x.com/danshipper/status/2131471022029160857

**Sam Altman（OpenAI）**
GPT-5.2 上线满一年，他转了一条波浪模拟的 demo 顺手庆祝。
https://x.com/sama/status/2131569901655429287
https://x.com/sama/status/2131570395572842785

## PODCASTS

**The MAD Podcast with Matt Turck — Every Piece of Software Will Need to Be Rewritten | Matan Grinberg (Factory)**

核心结论：Factory 联合创始人兼 CEO Matan Grinberg 判断，接下来 6 到 12 个月，所有软件都会被重写一遍，而且每当新的前沿模型发布，还要再重写一遍。

为什么该听：Matan Grinberg 在理论物理（含量子物理）做了十年，之后转向做「会写代码的 AI agent」，三年把 Factory 做到 50 亿美元估值。他带着一个特殊视角谈这件事：既是造工具的人，又是加密体系被 AI 冲击时的当事人。

背景：录制那周，美国政府宣布 AI 公司的发现触及当前绝大多数在用的加密算法，企业需要迁移到 post-quantum 标准。Matan 的判断是要担心但不要恐慌，关键是改掉「软件写好就能安全几年」的假设，把修复周期压缩下来。他和团队在 24 小时内开源了一个叫 migrate post quantum 的 skill：扫描代码库、找出 RSA 和 Diffie-Hellman 这类旧算法的薄弱点、改造实现并提交 PR。

几个反常识的点：
- 真正的风险不是 RSA 明天就崩，而是发版节奏跟不上。模型每几个月变一次能力，软件的修复周期必须跟着缩到几周甚至几天。
- 「软件工厂」不是新概念，每个做软件的公司早就有，只是很乱。区别在于把它自动化，并把票据如何产生、如何流转也纳入流水线。
- 他不认同「AI 队友」范式：队友会继承人的权限，于是企业里会多出一套影子组织，把百年来形成的金字塔结构原样复制到 agent 身上，锁死在局部最优。
- 瓶颈不在模型能力。引用一项针对 655 家公司的研究：agent 让 PR 数量涨了 36%，完成的工作只涨 14%，评审时间涨了 56%。他的结论是，coding 从来不是最难的部分，难的是理解问题的约束，并稳健、高效、安全地解决它。
- 组织资产的沉淀方式也在变：把口头规范写进 lint 规则、CI 检查、design system 和 pre-commit hook，而不是塞进 agent 的 context window。context 塞满必然导致 context rot，能落成确定性校验的都该落下去。
- harness 这层的经验是模型无关反而更强：多支持 OpenAI、Anthropic、Google 和开源模型，harness 会被逼出更通用的抽象。他的类比是，数据之于模型，就像模型之于 harness。
- 商业判断更反常识：很多客户里开源模型已经占了 50% 以上的 token，原因之一是 frontier 模型会拒绝网络安全防御请求，防守方必须准备不依赖它们的方案。
- 心态层面：硅谷习惯谈 10 倍，大企业习惯谈 10%，他觉得大企业至少得先接受 2 倍这个目标。

金句：
"I think coding was actually never the hard part of software development. The hard part is understanding the constraints of the problem that you're trying to solve and then solving it in a manner that is robust, efficient, and these days, really importantly, secure."
（写代码从来都不是软件开发最难的部分。难的是理解你要解决的问题的约束，然后以稳健、高效、并且在今天这个时代还必须安全的方式把它解出来。）

视频链接：https://www.youtube.com/watch?v=6X2Hd64_9Ks

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders
