# 2026-12-13 MAD Podcast｜Every Piece of Software Will Need to Be Rewritten | Matan Grinberg (Factory)

- 来源：The MAD Podcast with Matt Turck（Mat Turck 主持）
- 页面：https://www.youtube.com/watch?v=6X2Hd64_9Ks
- 标题：Every Piece of Software Will Need to Be Rewritten | Matan Grinberg (Factory)
- 发布：2026-12-10 12:30 UTC（feed 标记 publishedAt 2026-12-10T12:30:00.000Z）
- 产出时间：2026-12-13 08:01（早报 autopilot SUP-206 运行窗口内产生，落在 `/root/.hermes/cache/scratch/transcript.txt` 与 `digest.json` 的 `podcasts[0].transcript`）
- 归档时间：2026-12-13（日报 cron 档 1 自动归档）
- 体量：71,606 字符完整逐字稿（sha256 `3b5c4c467a304d73…`）

> 归档理由：本稿在 12-13 早报 autopilot 跑通时落地在 Hermes scratch 目录（`/root/.hermes/cache/scratch/`）——该目录按设计会被清理，
> 且 `digest.json` 是 autopilot 每轮重写的抓取缓存。12-13 早报**飞书零投递**（连续第 13 天），内容若不进 Vault 就没有第二份副本。

---

## 这期在讲什么

Matan Grinberg（Factory 联合创始人兼 CEO，理论物理出身，Factory 估值 50 亿美元）的核心判断：**接下来 6 到 12 个月，所有软件都会被重写一遍，而且每当新的前沿模型发布，还要再重写一遍。**

几个值得记的点：

1. **改写周期必须压缩到几周甚至几天**：真正的风险不是 RSA 明天就崩，而是发版节奏跟不上模型变化——不能继续假设"软件写好就能安全几年"。
2. **录制那周的现实背景**：美国政府宣布 AI 公司的发现已触及当前绝大多数在用加密算法，企业需要迁移到 post-quantum 标准。他和团队在 24 小时内开源了一个 `migrate post quantum` skill：扫描代码库、找出 RSA / Diffie-Hellman 薄弱点、改造实现并提交 PR。
3. **"软件工厂"不是新概念**，每个做软件的公司早就有，只是很乱。区别在于把它自动化，并把"票据如何产生、如何流转"也纳入流水线。
4. **不认同"AI 队友"范式**：队友会继承人的权限，企业里会多出一套影子组织，把百年来形成的金字塔结构原样复制到 agent 身上，锁死在局部最优。
5. **瓶颈不在模型能力**：引用一项针对 655 家公司的研究——agent 让 PR 数量涨 36%，完成的工作只涨 14%，评审时间涨 56%。他的结论：写代码从来不是最难的部分，难的是理解问题约束并稳健、高效、安全地解决它。
6. **组织资产的沉淀方式变了**：把口头规范写进 lint 规则、CI 检查、design system、pre-commit hook，而不是塞进 agent 的 context window——context 塞满必然 context rot。
7. **harness 层越模型无关越强**：多支持 OpenAI / Anthropic / Google 和开源模型，会逼出更通用的抽象。类比：数据之于模型，就像模型之于 harness。
8. **商业上的反常识**：很多客户里开源模型已占 50% 以上 token，原因之一是 frontier 模型会拒绝网络安全防御请求，防守方必须准备不依赖它们的方案。

金句：

> "I think coding was actually never the hard part of software development. The hard part is understanding the constraints of the problem that you're trying to solve and then solving it in a manner that is robust, efficient, and these days, really importantly, secure."

（写代码从来都不是软件开发最难的部分。难的是理解你要解决的问题的约束，然后以稳健、高效、并且在今天这个时代还必须安全的方式把它解出来。）

> 逐字稿为本篇归档主体；完整内容见同目录 `podcast-transcript.txt`。

---

## 关联

- 同日早报素材：`../../AI-Builders 早报素材/2026-12-13 早报素材/`
- 同日早报正文：`../../AI-Builders 早报素材/2026-12-13 早报正文/`
- 早报投递状态：零投递（飞书主应用 `cli_a6fc25021df8d013` 服务端授权失效 `10014 app unauthorized`；lark-cli 侧 `20009 应用未安装`；备用 bot 不在目标 p2p 会话）
- 12-13 早报 issue：SUP-206（内容跑通、中文正文已生成，飞书投递受阻）
