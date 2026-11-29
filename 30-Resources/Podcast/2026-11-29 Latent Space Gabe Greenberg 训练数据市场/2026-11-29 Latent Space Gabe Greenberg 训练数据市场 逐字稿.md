# 2026-11-29 Latent Space｜Gabe Greenberg：AI 训练数据市场

- 来源：Latent Space（YouTube）
- 页面：https://www.youtube.com/watch?v=lCtMq8jegvo
- 标题：Inside the AI Training Data Market — Gabe Greenberg, G2i
- 嘉宾：Gabe Greenberg（G2i CEO，人才招聘起家，现做 human data 与 computer use 训练数据、RL 环境与标注基础设施）；主持：Swyx
- 发布：2026-11-27 22:19 UTC
- 产出时间：2026-11-29 08:00（早报 autopilot 当日跑通时落地于 `/tmp/fb-digest.json`）
- 归档时间：2026-11-29（日报 cron 档 1 自动归档）
- 体量：37,601 字符完整逐字稿

> 归档理由：11-28 的早报逐字稿因主机重启清空 `/tmp` 且当时未入库，已永久丢失。今天这期在 24 小时窗口内立即归档，避免重演。

---

## 这期在讲什么

1. **训练数据已经变成一门「人写」的生意**：一年半前实验室买数据要的是量、正确性、benchmark 往上走；现在要的是 gap analysis、partnership，是「行为」和「品味」。原话：「他们不会靠降价打败你，他们会靠『这个更好』打败你，而且愿意为质量付钱。」

2. **规模与商业性已跑通**：去年 1500 万美元，今年目标约 1 亿美元，无 VC 背书且盈利，客户基本就是 frontier lab（五到六家）。可触达市场约 100–150 亿美元量级，在 coding、knowledge work 方向做到顶级的供应商没几家。

3. **技术核心是难度标定**：任务做得太难就变成 eval，太容易就一文不值。正确位置是「刚好比模型今天能做到的再高一点点」。RL 环境里有 verifier、有 task、有 seed data，层次比生产软件复杂得多。

4. **瓶颈从数量变成质量差距**：做数据的人从早期的低价 RLHF 标注（判断哪个样本读起来更好），换成 staff 级工程师做有品味的复杂数据集。

5. **独家数据只对最前面一两家装行情**：卖给四家意味着那家能拿到折扣，多数实验室更愿意要便宜的非独家数据。

6. **实验室不自建团队的原因不是钱，是杠杆和复杂度**：一个项目漏斗里可能有过六千人，牵涉供应链、保密、CISO 能力、竞对冲突——「不是财务开销，是 leverage，你人不够用。」

7. **反直觉的成本结构**：post-training 吃掉的总算力有时已超过 pre-training，数据预算占比正从 2%–3% 升向 4%–6%，他甚至说这个数字可以 argue 到 50%（数据好就少浪费算力）。实验室的真实约束是时间：算力在那儿空转，需要「此刻能拿到的最好的数据」。

8. **原始公司数据的门槛也涨了**：四个月前什么都能卖，现在至少要几 TB 数据、10 人以上团队，价值在于跨工具的一致性（GitHub、Linear、Slack 上同一项目历史打通），对 computer use 训练极关键。

9. **下半年预测**：robotics 和 3D world model 最热（还能签六个月合同）；legal 和 finance 空间仍大；computer use 空间仍大；3D、CAD、机械工程这类非软件工程方向会开始固化，芯片设计（Verilog 这类形式化描述）是明显强项，模拟芯片也在爆发。

10. **swyx 补充**：正在看一笔投资，方向是把 inference 成本砍掉 50%、数据损失只有约 1%；Gabe 认为明年会出现更多对现有架构的正面挑战。

11. **G2i 自研的多 agent 编排平台 ORC（orc.ai）**：Rust 写的、可私有部署，被内部当软件开发工厂用，客户包括安全团队、军方和油气行业。他坚持不叫它 software factory：「因为它是个操作系统。」

---

## 原始链接

- https://www.youtube.com/watch?v=lCtMq8jegvo
