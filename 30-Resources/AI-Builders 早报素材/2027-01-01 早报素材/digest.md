# AI Builders Digest — 2027-01-01

## X / Twitter

**Thibault Sottiaux（OpenAI，Codex & ChatGPT）：发布「致歉」长帖复盘 12 月高频发布，预告明日再有一次用量重置**
- 发出一篇高互动长帖（`28,781` 赞 / `1,582` 转发 / `4,043` 回复），以「我应该说声抱歉」开篇，回顾 OpenAI 在 12 月短短数周内集中发布了 **GPT-6.3 Astra、原生音视频理解、Codex Persistent 模式、Skydive、GPT-Live-1.2 与 GPT-Ada**，坦言「不管出于什么原因，这太密集了」。
- 提及此前给了 Astra 3 倍用量，但在使用中注意到数字在下降并多次介入；强调开发者「不应该靠打开 X 通知来决定今晚能不能睡觉」。
- 直言是自己亲自决定并关闭了速率限制（"that human was me"），日志显示限流在被禁用前一直按预期工作；最后以冷幽默/自嘲收尾：「坦白说，在宣布那是今年最后一次重置时，我已经排好了下一次。明天见。」
- 原文链接：https://x.com/thsottiaux/status/2138488687654748540

**Swyx（AI Engineer / Latent Space 主理人）：炮轰 Pangram 误报率，敲定 2027 首场伦敦 AIE 议题**
- **质疑 AI 检测工具 Pangram**：指出 Pangram 误报率「高得离谱」，竟宣传句级检测（sentence-level detection）；反问「你知道要累积多少熵才能在『100% 确定是 AI 写的』上成立吗？（前提还是你事先知道模型）」。认为部分作者写作量大到「是 AI 像他们，而不是反过来」，批评围攻当事人的风气，承认 Pangram 或许是好生意且可能是 SOTA，但营销被过度买账。*(注：被引用推文 `2138409491297394762` 原文不在本轮 feed 中)*
- **AIE London 2027（`https://aie.london/`）议题敲定**：11 个赛道涵盖 **Evals、Graphs、Security、Frontier AI、Sovereign AI、Context (MCP)、Outcome Engines、Verifiable Systems、System One models、Product Engineering、Technical Leadership**；CFP 次日截止。*(注：被引用推文 `2138224800896307510` 原文不在本轮 feed 中)*
- **内容分享**：推荐 `latent.space/p/aisys/` 上的 AIE Sydney 完整演讲与幻灯片。
- 原文链接：
  - https://x.com/swyx/status/2138456364330443216
  - https://x.com/swyx/status/2138431656059109403
  - https://x.com/swyx/status/2138376846370885756

**Guillermo Rauch（Vercel CEO）：更新后量子检测指南，称 2026 年 PR 合并速率飙升、2027 更快**
- 宣布更新 `https://ismywebsitepostquantum.vercel.app/` 最新指南，称 **P-256 / Ed25519 现已正式弃用（officially deprecated）**。*(注：按原推转述，具体适用范围以该站点说明为准)*
- 发布视频感叹：「每一粒沙子都是一次合并的 PR。2026 年出现了巨大的加速，2027 年还会更快。」
- 另转发 `@vercel` 安全动态并配文「Vercel's got your back 🔒」。*(注：被引用推文 `2138453428569362532` 原文不在本轮 feed 中)*
- 原文链接：
  - https://x.com/rauchg/status/2138481898263556439
  - https://x.com/rauchg/status/2138451554386813098
  - https://x.com/rauchg/status/2138454083388518872

**Aaron Levie（Box CEO）：编程时间分配彻底反转，反馈周期从数月缩至数天**
- 认为编程是极少数「很难找到愿意退回旧方式的老手」的领域：过去大半时间耗在枯燥但必要、客户直接感知价值低的脏活上；如今时间结构几乎完全反转，更多精力放在有趣的核心问题上，且软件交付反馈周期从**数月缩短到数天**。
- 指出并非所有职业都会有同等体验，但据其听闻，医生、建筑师、律师等存在大量重复长尾工作的行业已出现类似反馈。*(注：被引用推文 `2138032323748929607` 原文不在本轮 feed 中)*
- 原文链接：https://x.com/levie/status/2138161568659677228

**Dan Shipper（Every CEO）：复盘一年前的 2026 AI 预测并逐项打分**
- 发布 2026 年度 AI 预测复盘章节清单（总时长约 44 分钟以上，推文未附视频链接），议题包括：
  - 2026 作为「agent 原生软件之年」；
  - AI 订阅成为新的手机流量套餐；
  - **他预测失误的 Cursor 判断**；
  - 知识工作者离开终端；
  - Proof 走红、崩溃并演化为 Every benchmark；
  - 「两片披萨」小团队配置：一个海盗 + 一个架构师（one pirate and one architect）；
  - 一个公司级 agent 胜过人手一个个人 agent；
  - AI 创造更多工作，而非大规模失业；
  - 哪些场合他宁愿读 AI 写的内容。
- 原文链接：https://x.com/danshipper/status/2138273921585774879

**Madhu Guru（Meta AI 高级总监；前 Google Gemini / Veo / Nano Banana 负责人）：医疗 AI 的领先指标可能是患者提问质量**
- 提出观察假设：AI 对医疗影响的先行指标，或许是患者先用 AI 查阅病情后再带给医生的问题深度、广度与严谨度，尤其在疑难杂症上。
- 分享个人经历：近期就诊两位不同医生时带去了 AI 研究资料，两位医生均认为其中一些意外假设站得住脚、认可建议检查项的创造性，并索要详细笔记跟进。他判断规模化健康结局改善仍需更长时间衡量，向医生群体征集一手观察与数据。
- 原文链接：https://x.com/realmadhuguru/status/2138414517575107061

**Amjad Masad（Replit CEO）：力挺黄仁勋，批评 AI 圈与政界的「厌世」倾向**
- 发长帖（`2,597` 赞 / `206` 转发）称许多 AI 从业者抱有明确的厌世态度（misanthropic），这也是他为 Jensen Huang 辩护的原因之一：在他看来，黄仁勋是少数相信 AI 可以且应当成为人类可控、人人可用工具的领袖，认为 AI 安全是可解的技术问题；并称其成为替罪羊并不意外，因为政治建制派同样偏向厌世。
- 原文链接：https://x.com/amasad/status/2138187559565971732

**Peter Yang（Behind the Craft / Creator Economy）：普通人更看重「够用的智能 + 出色个性」**
- **AI 产品观点**：对大多数普通用户而言，「智能」或许不像圈内人想象得那么重要——大多数人更偏好一个**智能够用、个性出色**的 AI。
- 另 1 条为非 AI 娱乐预测（HBO 新版《哈利·波特》完结后将比《权力的游戏》更受欢迎）及 1 条 newsletter 推广（`https://creatoreconomy.so/`，110,000+ 订阅者）。
- 原文链接：
  - https://x.com/petergyang/status/2138443332359700723
  - https://x.com/petergyang/status/2138460521330598397
  - https://x.com/petergyang/status/2138490568531669016

**Zara Zhang（follow-builders 作者）：48 小时为 20+ 人重做网站圣诞礼物**
- 分享小项目：作为圣诞礼物，团队在 **48 小时内重做了 20+ 人的个人/产品网站**（引用 `@pomeloapp` 推文 `2138448513528979910`，原文不在 feed 中）；并另发 2027 可打印日历链接（`https://zara.pomelo.app/2027calendar/`）。
- 原文链接：
  - https://x.com/zarazhangrui/status/2138455042109985173
  - https://x.com/zarazhangrui/status/2138401350375633297
  - https://x.com/zarazhangrui/status/2138401420961546547

> 本期无实质 AI 内容的 builder（2 位）：**Matt Turck**（谈常春藤、顶级 VC、顶级投行构成的自我强化筛选循环，非 AI 主题，https://x.com/mattturck/status/2138332816811450601）、**Nikunj Kothari**（Udaipur 四代同堂家庭旅行告别贴，https://x.com/nikunj/status/2138301538154291267）。

## Official Blogs

本期 `feed-blogs.json`（回看窗口 72 小时）无新增官方博客文章（`blogPosts: 0`）。

## Podcasts

**Latent Space — How AI Agents are Transforming Healthcare | Dhruv Parthasarathy, Commure**

**核心论点：美国医疗的真正痛点不是临床模型演示，而是极度破碎的支付与行政官僚系统；AI Agent 正在接管约 70%~90% 的账单申诉与门户操作，但真正的壁垒与长期价值在于做端到端的 AI 原生核心平台（EHR + 账单 + 分诊）及把前线定制沉淀为通用模块。**

- **从 CNN 血检硬件到医疗全栈平台**：
  - 嘉宾 Dhruv Parthasarathy 约 9~10 年前创办 Athelas，起初在 CNN 热潮后用微型显微镜 + 相机做血涂片细胞分类与 CBC 计数，并走通临床试验与 FDA 获批（至今仍有数千名肿瘤化疗患者在家监测中性粒细胞减少症）。
  - 为解决诊所计费痛点，团队先后切入远程患者监护（RPM）账单、全诊所账单（RCM）、病历文档、EHR 和分诊（intake）。2023 年 10 月与 General Catalyst 孵化的 **Commure**（服务 HCA、Jefferson 等大型医疗集团）完成体量相近的合并，打通中小独立诊所与大型医疗系统两类市场。
- **行业结构真相**：
  - 独立医生诊所占比从 2012 年的约 **60%** 降至 2024 年的约 **42%**（节目所引数据）：一方面行政、合规、雇佣账单专家的负担让医生精疲力竭；另一方面医院为减少患者「漏出（leakage）」，大举收购门诊作为肿瘤、心脏、骨科等高毛利手术的导流入口。
  - 约 **50%** 的个人破产与医疗费用相关；美国医疗费用飙升的主要驱动力是**医生周围不断膨胀的行政官僚体系**，而非通胀调整后的医生收入。定价上，CMS（Medicare）费率表是全行业锚点，商业保险通常按 1.1x~1.3x 谈判。
- **诊所端到端 6 步工作流（RCM 全链路）**：
  1. **前端分诊（Intake）**：排班约束、患者外呼/来电（AI 语音 Agent）、处理传真转诊（谁抢先联系谁拿患者）；
  2. **核保与预收（Coverage & Upfront）**：检查资格与事先授权（Prior Auth）、核对保单细分项（如 UnitedHealth 下数千个子保单）并现场收取自付额/免赔额（否则人走后极难追回）；
  3. **问诊与病历（Visit & Note）**：AI 汇总跨系统前情摘要；环境式 AI（Ambient AI）将问诊音频转为合规可计费病历；
  4. **编码（Coding）**：把病历转化为保险费率表 SKU，中/高复杂度差异可达 **1.5 倍**，医生须最终签字确认；
  5. **提交理赔（Submit Claim）**：经 clearinghouse 按正确子保单路由并附医疗必要性证据（部分工伤赔付仍需纸质邮寄）；
  6. **判定与对账（Payer Decision & Reconciliation）**：核对 EOB/ERA 与银行大额合并打款流水，排查低付/漏付（underpayment detection），发起申诉或仲裁。
- **AI Agent 实战数据与「双向军备竞赛」**：
  - Commure 的 Agent 已处理大部分账单工作：**约 70% 的申诉（appeals）由 Agent 撰写并发送，约 90% 的保险门户状态判定（portal decisions）由 Agent 完成**。
  - **反常识真相**：这是一场双向战争——保险公司同样用 AI 应对电话与拒付，且合同普遍禁止机器人外呼（被抓到可能解约）。Dhruv 指出外呼并非高杠杆战场；**真正的利润在于首轮把理赔干净提交出去（clean claims）**——即便运营良好的诊所，首轮通过率（first pass rate）也往往只有 80% 左右（15%~20% 被拒），一旦进入拉锯战，预期回款每天都在贬值。
  - **对人力的影响**：大型医疗系统并非直接裁光账单团队，而是解除「招不到账单专家」导致的增长瓶颈，把人力转向更贴近患者的前台留存与获客（lead generation）。
- **采购周期与竞争格局判断**：
  - **Ambient Scribe（环境式 AI 病历）窗口已关**：3 年前还是好切入点，如今已被平台与 EHR 吸收，单点创业公司很难独立做大。
  - **当前采购波**：AI 呼叫中心、AI 原生账单（RCM）、传真转诊管理。
  - **未来 18 个月最大采购波**：回归 **EHR 核心平台本身**（Epic 专注学术医疗中心与大医院，剩余约 **50%** 市场仍运行在老旧 EHR 上），以及从「提效」转向「增长优化（获客与留存）」。
  - **VC 买医院（General Catalyst × Summa Health）**：不是把医院当危险的「实验室」，而是用自有资本下场（skin in the game），打造敢于拥抱新技术的标杆医院（类比 Anthropic 内部高频用自家模型并公布 10x 提效），打破医疗 CIO 的观望惯性。
- **AI 时代工程组织与 FDE（前线部署工程师）**：
  - **设计权重上升**：写代码更快意味着「往错误方向冲得也更快，糟糕决策的成本飙升」（借用 Elon 的 vector theory of management）；团队投入更多时间在产品/技术设计评审上，直接跳过传统冗长 MVP 阶段，角色更强调通才化。
  - **FDE 已运行 3 年以上**：大医院 CEO 要求团队用 AI 提效，但中层无从下手（如 Apollo 图表显示非科技行业 AI 支出高但 S&P 生产率未显著抬升）。FDE 负责将客户模糊意图转化为落地模块，核心纪律是**抽象沉淀回平台，避免沦为定制咨询外包**（类似 Palantir 从大数据仓库向上构建应用平台）。
- **合并复盘 4 条经验**：① 尽早做出产品与文化关键决策，把心智空间还给团队；② 主动在对方组织建立信任与核心关系；③ 从第一天起打造共同胜利（collective win）并讲清楚合并叙事；④ 人员冗余调整要透明且迅速。

- **金句**：
  > "You can run in a direction, which might be the totally wrong direction, way faster and way more aggressively. So the cost of bad decisions has also gone way, way up."
  > （你可能会以更快、更激进的速度冲向完全错误的方向——糟糕决策的成本也大幅飙升了。）
- **链接**：
  - 视频单集（经 Latent Space YouTube Atom feed 反查补全）：https://www.youtube.com/watch?v=RlczppXDDs8
  - Feed 原始频道页：https://www.youtube.com/@LatentSpacePod
  - 逐字稿归档：`~/obsidian-vault/30-Resources/Podcast/2027-01-01 Latent Space Dhruv Parthasarathy Commure 医疗 AI Agents/podcast-transcript.txt`

---

## 统计、置信度与数据质量说明

- **上游数据源**：`https://raw.githubusercontent.com/zarazhangrui/follow-builders/main/`（`feed-x.json`、`feed-podcasts.json`、`feed-blogs.json`），拉取时间 `2027-01-01 08:32 CST`。
- **数据体量与去重**：
  - X：11 位 builder、19 条推文（ID 区间 `2138161568659677228` ~ `2138490568531669016`）；与 Vault 全部历史归档（JSON + Markdown）的 **511 条**唯一推文 ID **零重叠（0/19）**。
  - Blogs：0 篇（`lookbackHours: 72`）。
  - Podcasts：1 期新节目（RSS `publishedAt: 2026-12-30T22:38:12.000Z`，YouTube `2026-12-30T18:47:58+00:00`，逐字稿 `106,181` 字符 / `1,195` 行）。
- **时效与缺口提示**：
  - **feed 生成时间偏移**：三份 feed 的 `generatedAt` 均为 `2026-12-31T06:29:52Z~58Z`（北京时间 `2026-12-31 14:29`），距本任务运行（`2027-01-01 08:32 CST`）约 **18.05 小时**。
  - **推文新鲜度**：最早 `2026-12-30 14:33:37 CST`（`levie`），最新 `2026-12-31 12:20:57 CST`（`petergyang`，滞后 `20.20` 小时）；仅 **9/19** 条落在过去 24 小时（`2026-12-31 08:32` ~ `2027-01-01 08:32`）内。
  - **播客滞后提醒**：反查 Latent Space 官方 YouTube Atom feed 发现已有更新一期（`2026-12-31T23:48:56+00:00`，*Creating Luck and Latent Space ft @pragmaticengineer  and 2026 Greatest Hits (Year in Review)*，`https://www.youtube.com/watch?v=yqnEXp6Zsi0`），因晚于上游 feed 生成时间，尚未进入本期 `feed-podcasts.json`。
  - **上下文缺失**：`feed-x.json` 不含被引用推文原文，涉及引用评价的条目（Swyx、Guillermo Rauch、Aaron Levie、Zara Zhang）已如实标注；Dan Shipper 预测复盘帖未附视频 URL；Guillermo Rauch 的 P-256/Ed25519 弃用表述按原推转述，未做外部核验。
  - **ASR 专有名词与口语误差**：播客逐字稿来自自动转写、未经人工校对，存在如 `Atala's`/`Athalis`（Athelas）、`Kamir`/`Come hear`（Commure）、`Dental Catalyst`（General Catalyst）、`Haymont`（应指 Hemant）、`CommNet`（ConvNet/CNN）、`ER follow-up`（AR follow-up）、`ER-`（ERA）等音译误差，以及合并年份前后口语表述差异（2023 年 10 月 vs `'24`），引用专有名词与数据前建议核对原视频。
  - **无实质 AI 内容 builder**：2 位（Matt Turck、Nikunj Kothari）；Peter Yang 含 1 条 AI 产品观点、1 条娱乐预测与 1 条 newsletter 推广。
- **交付状态**：本地正文与原始素材已落盘；笔记本 PARA 同步结果见同目录 `status.md`；未向飞书等外部群发送。

Generated through Follow Builders upstream feeds: https://github.com/zarazhangrui/follow-builders
