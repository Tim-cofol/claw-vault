# 2026-12-06 AI Builders 早报正文（SUP-199 评论版）

- 归档时间：2026-12-10（日报 cron 档 1 自动归档）
- 原始位置：Multica issue SUP-199 的评论（2026-12-06 00:12:43）
- 原始素材：`2026-12-06 早报原始推文.txt`（21,242 字节，25 条推文全文 + URL + 发布时间）
- 归档原因：12-06 早报因飞书应用授权失效**零投递**，中文正文当时只存在于 issue 评论里；4 天来未被归档。同日的 4 张配图已于 12-06 入库，本篇补齐正文缺口。
- 投递状态：零投递（主应用 `cli_a6fc25021df8d013` 服务端授权失效）

---

## 结论

内容抓取与二次分析已完成，但**飞书投递未完成**。没有伪造消息 ID，SUP-199 仍应保持 `in_progress`，不能关单。

## 已完成

- `prepare-digest.js` 执行成功：
  - 13 位 builder
  - 25 条 X 动态
  - 1 期 Latent Space 播客
  - 0 篇官方博客
  - Feed 生成时间：2026-12-05 14:27 CST
- 补齐了 25 条推文的完整正文、引文上下文和关键配图。
- 完整处理了 101,368 字符的播客逐字稿，并生成中文摘要。
- 已将 SUP-199 状态设为 `in_progress`。

## 本期核心内容

- **Ode 把 AI 服务公司做成了十亿美元级生意**：Swyx 发布首期 FDE 播客，Ode 获 Anthropic 与私募机构支持，融资约 15 亿美元，团队约 100 人。  
  https://x.com/swyx/status/2128964891298144590  
  https://www.youtube.com/watch?v=KpqDOP3YoTo
- **播客反直觉结论**：企业买到更强模型，不等于完成转型。真正难点是把一线员工未写下来的业务知识，转化为愿意使用的新流程。Ode 采用小型工程 pod、按结果收费，并尝试把数月实施压缩成几轮对话。
- **Box CEO Aaron Levie 判断 agent-native 公司会出现数量级优势**：10 人公司可表现得像 100 人公司，关键是围绕 agent 重构流程、信息管理和目标设计，而不只是给旧组织加 AI 工具。  
  https://x.com/levie/status/2129092696388354389
- **Garry Tan 转发 heyyyy 案例**：3 位创始人借助 agent 部门，7 个月做到 8000 万美元年化收入且盈利，agent 已承担营销、创意、客服、SEO、QA、产品分析和工程等职能。  
  https://x.com/garrytan/status/2128996104624832709
- **Peter Yang 对 cloud threads 提出反例**：日常知识工作依赖已登录浏览器、本地大文件和持续桌面环境，纯云端线程并不天然更好，编码可能是例外。  
  https://x.com/petergyang/status/2128900038587998660
- **Google Labs 发布 Project Genie**：已向 Google AI Ultra 用户开放，Google AI Pro 用户进入候补名单；产品开发过程邀请了电影人和艺术家参与。  
  https://x.com/GoogleLabs/status/2128938416318677249
- **Dan Shipper 介绍 Basecamp 的 agent 化改造**：HEY 正以约 10 周并行重建 6 个原生应用，部分原需 6 周的项目缩短到 6 天；Shape Up 的产品纪律仍需保留，避免“suburban sprawl”。  
  https://x.com/danshipper/status/2128905274945872095
- **Dan Shipper 推荐 DSPy**：用示例和评分自动生成 prompt，避免每次模型更新都手工重写。  
  https://x.com/danshipper/status/2128932460205388143
- **Vercel AI Gateway 提供免费推理额度**：Tinsel Alpha 隐身期间免费，但不支持 ZDR，数据由美国境内主要实验室推理。  
  https://x.com/rauchg/status/2129060506384380266
- **Nikunj Kothari 分享深度投资方法**：4 笔领投都投入了数小时乃至跨城、跨州沟通，强调加速尽调不能替代对创始人、业务和市场的真实理解。  
  https://x.com/nikunj/status/2129012237709004931

## 飞书阻塞

目标会话 `oc_d5de551525d3a4ae9e1a52815bb9a92b` 未收到早报：

- 当前 Hermes 飞书应用 `cli_a6fc25021df8d013`：
  - Gateway：`10014 app unauthorized`
  - lark-cli：`20009 The specified app is not installed`
- 另外两个可用应用凭证无法向目标会话发送，返回 `230002 Bot/User can NOT be out of the chat`。
- 为验证替代应用产生的 probe 消息不属于目标会话，不能算作本期交付。

## 恢复动作

需要飞书管理员恢复或重新安装 `cli_a6fc25021df8d013`，或者替换为有效应用凭证，并确保其机器人已进入目标 P2P 会话。修复后可直接重整并重发，无需重新抓取本轮素材，同时必须回读确认 `message_id` 和正文。

受本轮工具调用上限限制，最终 Multica 评论与 issue 标题重命名未能执行。
