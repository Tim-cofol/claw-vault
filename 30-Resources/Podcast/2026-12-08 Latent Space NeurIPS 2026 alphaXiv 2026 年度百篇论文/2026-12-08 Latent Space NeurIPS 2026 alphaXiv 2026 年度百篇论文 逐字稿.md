# 2026-12-08 Latent Space｜NeurIPS 2026 Preview：alphaXiv 年度百篇论文

- 来源：Latent Space（swyx 主持）
- 页面：https://www.youtube.com/watch?v=w-qJVSKI0zk
- 标题：NeurIPS 2026 Preview: alphaXiv's Top 100 Papers of 2026（视频实际标题：The 2026 AI Reading List for Engineers — From Recursive Language Models to DeepSeek）
- 发布：2026-12-06 05:37 UTC（feed 标记 publishedAt 2026-12-06T05:37:01Z）
- 产出时间：2026-12-08 08:01（早报 autopilot SUP-201 跑通时落地，嵌在 `/tmp/fb-digest.json` 的 `podcasts[0].transcript`）
- 归档时间：2026-12-08（日报 cron 档 1 自动归档）
- 体量：96,534 字符完整逐字稿（sha256 `5693745ab2103409…`）

> 归档理由：本稿在 12-08 早报 autopilot 跑通时落地在 `/tmp/fb-digest.json`——该文件**每天被 autopilot 用同一文件名重写**（`fb-digest*.json` 已被扫描器按 basename 永久排除），下一次跑通就会把上一期的逐字稿直接覆盖掉。12-08 早报又因飞书应用授权失效**零投递**，用户既没收到摘要，逐字稿也随时会被覆盖。按档 1 规则立即归档。

---

## 这期在讲什么

1. **核心命题：模型能力被前沿实验室锁死之后，学术界把算力省下来还能做什么。** alphaXiv 三位联合创始人 Rehaan Ahmad、Lino Le Van、Daniel Kim 在 NeurIPS 2026 悉尼开会前公布年度 Top 100 论文，主持人是 swyx 与 alphaXiv 的 Vibhu Sapra。背景是论文量的爆炸：十年涨了 16.7 倍，仅 10 月单月 arXiv 就约 4 万篇，NeurIPS 现场 3 万人。

2. **选法**：先按 alphaXiv 站内阅读量排出初始名单，再请领域内研究者过滤灌水论文、补上被阅读量埋掉的好论文。名单分十个主题：agents 与可靠性、推理与后训练、推理系统、架构、可解释性与安全、评测、开放模型、diffusion 与 flow 模型、机器人与世界模型。

3. **最重要的结构性判断是学术重心的迁移。** Rehaan 说得很直白："你没法进来就说'我有个新的后训练配方，在 terminal bench 上直接杀'，那太贵了，跑不起。" 今年高价值论文分两类：一类是解释"为什么会这样"的分析型论文，一类是不需要巨额算力就能验证的方法论论文。

4. **四篇必读**：Rehaan 选的 Finetuning with Sampling、Lino 选的 LeJEPA、Daniel 和 swyx 都选的 Recursive Language Models、Vibhu 选的 Xiaomi MiMo-V2.6。

5. **RLM（Recursive Language Models）**：给模型一个 REPL，让它写代码去翻自己的 context，从而处理超长输入并扩展 test-time compute，agent 可以再派生子 agent、嵌套子 agent。已外溢到 Prime Intellect 的 Prime Agent 和 Anthropic 讲动态工作流的那篇博客。

6. **后训练与持续学习**：on-policy self-distillation 被吹成"持续学习的银弹"，现实是它没有银弹——学会新任务就会忘掉旧任务，两者只能互相换。Denser ≠ Better 那篇论文直接给出了边界。根因在教师侧：用一个已经会推理的模型去学生成数学解，它会把中间的回溯和犹豫全部跳过，走捷径，落进局部最优。不过这条路便宜，几小时 GPU 就能跑数学实验。

7. **Fine-tuning with Sampling** 是 Rehaan 押注的第三条路，介于 SFT 和 RL 之间：让基础模型用自己的话重写专家解答，用 Monte Carlo 采样生成一批轨迹，再对这些轨迹做 SFT。成本远低于 RL，又比纯 SFT 更贴模型自己的表达方式。

8. **预训练有回潮信号**：OpenAI 公布的 base model perplexity 曲线在 2026 年重新抬头，"预训练收益已经见底"的说法被推翻。

9. **推理与 kernel 是今年变化最大的方向**：HawkEye 显示 2026 年是 agent 真的能写出好 kernel 的第一年（去年不行）；OpenAI 把消费端价格砍掉约 80%，理由是模型已经能自己重写推理栈；diffusion 在这里也找到了位置，DFlash 和 DSpark 让 diffusion 当 drafter 来加速自回归解码。

10. **架构上没有全局通吃解**：Loop transformer 在降困惑度上不如老老实实堆 n 层不同参数，但在推理任务和省显存上有优势。DeepSeek-V4.1-Flash 被认为该改名叫 V5，因为它彻底换了架构——因果编码器-解码器、KV cache 强压缩、n-gram 机制。

11. **可解释性那一段的反例很值得看**：Dead Salmon 论文发现，在随机初始化的 BERT 上跑稀疏自编码器也能拿到"高于随机"的结果，暗示很多 interpretability 发现可能是方法本身的产物而非模型的性质，这跟那个著名的"死鲑鱼"fMRI 研究是同一个道理。Stealing reasoning traces 那篇则直接逼 Anthropic 改了缓存策略——跨模型家族能读出 API 里携带的历史消息，甚至泄出过 API key。Mind Viruses 展示恶意 prompt 在共享记忆的多 agent 之间自我传播，Hugging Face 的多 agent 事故是现实回声。

12. **机器人与世界模型**：π₀.₇ 让不少机器人博士生改变了先验——模型足够通用的话，人就不必再提供示范数据。Fast-WAM 的发现更漂亮，把视频预测和动作预测一起训练，动作成功率从大约 10% 拉了上来，而且推理时可以直接跳过视频生成。折叠毛巾的时候，你不用先想象毛巾。

13. **工具层面**：alphaXiv 放出了 OpenResearch（面向超长周期、上下文很大的研究任务的研究 harness）和《The Society of AI Scientists》（讨论不同机构的 agent 如何协作解题）。Lino 已经用 auto research 在 JPEG XL 编码速度上做出 5% 到 10% 的提升，并往上游提了 PR。

---

## 关联

- 同日早报正文见 [[2026-12-08 AI Builders 早报正文]]
- 逐字稿原件：`podcast-transcript.txt`（同目录）
