# 2026-12-04 Latent Space｜Inside Ode：Anthropic 背书下的 15 亿美元 AI 服务生意

- 来源：Latent Space（YouTube）
- 页面：https://www.youtube.com/watch?v=KpqDOP3YoTo
- 标题：Inside Ode with Anthropic's $1.5B AI Services Bet | Eddie Siegel & Hugh Wimberly
- 嘉宾：Eddie Siegel、Hugh Wimberly（Ode）；主持：Swyx
- 发布：2026-12-04 19:38 UTC
- 产出时间：2026-12-06 08:01（早报 autopilot SUP-199 跑通时落地于 `/root/multica_workspaces/supertim-6442b257efff/sup-199-ba546a4cf0cd/workdir/`）
- 归档时间：2026-12-06（日报 cron 档 1 自动归档）
- 体量：101,368 字符完整逐字稿

> 归档理由：本稿于 12-06 早报 autopilot 跑通时落地在 **Multica workdir**（不在 `/tmp`，也不在 Hermes scratch），当天早报又因飞书应用授权失效**零投递**——用户既没收到摘要，逐字稿也只躺在 autopilot 工作目录里。按档 1 规则立即归档，避免工作目录清理后永久丢失。

---

## 这期在讲什么

1. **Ode 想做的是「有史以来最大的服务公司」**。原话：「we wanted to build the biggest possible business… you can actually build a trillion-dollar services business.」传统服务公司靠 30 多人的团队交付；Ode 的赌注是模型能力已经足够，让服务生意可以规模化。

2. **Anthropic 与私募的背书**：融资约 15 亿美元，团队约 100 人。信号是——连模型厂商都在往「亲自做交付」的方向走。

3. **反直觉结论：买到更强的模型 ≠ 完成转型**。真正的难点是把一线员工**没写下来的业务知识**，转化成员工愿意使用的新流程。

4. **Ode 的组织形态**：小型工程 pod、按结果收费（不按工时）、尝试把数月实施压缩成几轮对话。

5. **Aaron Levie（Box CEO）的数量级判断**：agent-native 公司会出现数量级优势——10 人公司表现得像 100 人公司，关键在围绕 agent 重构流程、信息管理和目标设计，而不是给旧组织加 AI 工具。

6. **Garry Tan 转发的 heyyyy 案例**：3 位创始人用 agent 部门，7 个月做到 8000 万美元年化收入且盈利；agent 已承担营销、创意、客服、SEO、QA、产品分析和工程。

7. **Peter Yang 的反例**：日常知识工作依赖已登录浏览器、本地大文件和持续桌面环境，纯云端线程并不天然更好，编码可能是例外。

8. **Google Labs Project Genie**：已向 Google AI Ultra 用户开放，Pro 用户候补；开发过程中邀请电影人和艺术家参与。

9. **Dan Shipper 的 Basecamp 改造**：HEY 正以约 10 周并行重建 6 个原生应用，部分原需 6 周的项目缩短到 6 天；但 Shape Up 的产品纪律仍需保留，避免「suburban sprawl」。

10. **Dan Shipper 推荐 DSPy**：用示例和评分自动生成 prompt，避免每次模型更新都手工重写。

11. **Vercel AI Gateway 免费推理额度**：Tinsel Alpha 隐身期间免费，但不支持 ZDR，数据由美国境内主要实验室推理。

---

## 与 EDN / 战略判断的关联

Ode 的路径（把「没写下来的知识」转成 agent 可用的流程 + 按结果收费）与 EDN 讨论的「Agentic Ops 验收标准 = 有证据、能执行、验证体验改善」是同一件事的两面：**交付知识的载体从人变成流程**。如果这条路径成立，服务商的护城河不再来自实施人力，而来自「把隐性知识固化成 agent 流程」的能力——这恰好是 EDN 讨论中反复出现的「上下文 + 执行点 + 计量」三件套的商业化落点。

---

## 归档说明

- 逐字稿正文见同目录 `podcast-transcript.txt`（101,368 字符，与 autopilot `digest.json` 的 `podcasts[0].transcript` 逐字一致）。
- 本期早报（SUP-199，13 位 builder / 25 条推文 / 1 期播客 / 0 篇博客）**内容完整但飞书零投递**，issue 保持 `in_progress` 未做虚假 close-out。
