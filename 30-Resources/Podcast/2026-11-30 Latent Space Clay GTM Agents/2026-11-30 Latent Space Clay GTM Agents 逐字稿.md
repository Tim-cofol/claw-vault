# 2026-11-30 Latent Space｜Jeff Barg：Clay 如何构建 GTM Agent

- 来源：Latent Space（YouTube）
- 页面：https://www.youtube.com/watch?v=qjPcaZf_plo
- 标题：How Clay Builds GTM Agents — Jeff Barg, Head of AI
- 嘉宾：Jeff Barg（Clay 首席 AI 负责人，在职约两年）；主持：Swyx
- 发布：2026-11-26 22:44 UTC
- 产出时间：2026-11-30 08:00（早报 autopilot 当日跑通时落地于 `/tmp/fb-prep.json` 的 `podcasts[0].transcript` 与 `/tmp/fb/transcript.txt`，两处内容一致）
- 归档时间：2026-12-01（日报 cron 档 1 自动归档 · 连续第 2 天补救归档）
- 体量：94,273 字符完整逐字稿

> 归档理由：11-30 日报 cron 因工具调用额度耗尽中断（`[CRON_FAILURE]`），这期逐字稿虽已完整落地在 `/tmp` 却未入库。11-30 报告正文写明「今天必须落地到 Vault」，但该轮没来得及执行。扫描器在此期间又因 `find` 管道写法回归到「通用段 0 行」，一度连这期都看不见。**连续两天靠补救归档，等于把归档链路变成了被动救火。**

---

## 这期在讲什么

1. **Clay 的业务底座是 4000 万公司数据集 + agent 资格判定**。开场就用一个具体数字锚定规模：对全世界每家公司跑一遍「是不是我产品的合适客户」，全量成本约 1,500 美元。原话：「你完全可以想象问一句『这个客户适合我的产品吗？』，然后对全世界每家公司都跑一遍，出来大概 1,500 块钱。」

2. **用户明确不要「模型选择器」**。「我们的用户讨厌模型选择器，大多数客户根本不想看到它，看到反而会恼火。」并且刻意不追求 agent 明显强于「直接用 Clay + Claude Code」——这是一个反直觉的产品取向：**不把智能做成可见的卖点。**

3. **三段式定位：GTM 工程师 / FDE / AI 工程师**。Swyx 自己认领 AI Engineer（AI 工程师），Basil 讲 FDE（Forward Deployed Engineer），Clay 认领 GTME（go-to-market engineer）。Clay 品牌化了「go-to-market engineer」这个角色，对应 2010 年代「靠堆人做 pipeline」的旧范式被「直接给这些环节写系统」取代。

4. **聚焦是主动收敛的结果**：Clay 早期横向做招聘等多种方向，三年前主动决定「聚焦 go-to-market」，因为「我们想服务一个单一画像，这帮助我们做出了让 Clay 成功的东西」。

5. **Clay 官方定位是「creative tool for growth」**，标语是「Build systems to grow revenue」。Jeff 认为 go-to-market 本身就是一种创造性事业，而且「没有哪个竞品真的相信这一点」——品牌调性是论点的载体，不只是装修。

6. **规模数据**：Clay 成立约 7 年，最初就是电子表格形态的低代码工具，现在仍是「电子表格 + 深度集成 + 自动化」路线。

7. **模型在 agent trace 里仍然「有点笨」**：反复用同样的输入尝试 CLI 命令、却不会自我纠正。这是 2025 年底做 agent 工程时反复撞到的现实。

8. **ChatGPT Apps 首发合作方的经历**：Clay 是 ChatGPT Apps 的首发合作方，派了约 25% 的工程团队参与一个月，但「上线前两天被通知无限期推迟」。这是一个具体的外部依赖风险样本。

---

## 原始链接

- https://www.youtube.com/watch?v=qjPcaZf_plo
