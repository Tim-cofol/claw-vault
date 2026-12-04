# 2026-12-03 Latent Space｜Sri Kosuri：LLM 可能先掌握科学方法，再理解生物学

- 来源：Latent Space（YouTube）
- 页面：https://www.youtube.com/watch?v=lOqm7UGEbwo
- 标题：Why LLMs May Get the Scientific Method Before They Get Biology — Sri Kosuri, Octant
- 嘉宾：Sri Kosuri（Octant Bio 联合创始人兼 CEO）；主持：Swyx
- 发布：2026-12-03 02:15 UTC
- 产出时间：2026-12-04 08:00（早报 autopilot 当日跑通时落地于 `/tmp/podcast.txt` 与 `/tmp/fb-digest.json` 的 `podcasts[0].transcript`，两处内容一致）
- 归档时间：2026-12-04（日报 cron 档 1 自动归档）
- 体量：104,439 字符完整逐字稿（19,000 词）

> 归档理由：本期逐字稿于 12-04 早报 autopilot 跑通时落地 `/tmp`，但当天的 AI Builders 早报因飞书投递通道故障（主应用 `10014 app unauthorized`）**零投递**——用户当天既没收到早报摘要，逐字稿也只停留在 `/tmp`。按 skill 档 1 规则立即归档，避免 `/tmp` 轮转后永久丢失。

---

## 这期在讲什么

1. **核心论断：LLM 可能先掌握科学方法，再理解生物学**。原话：「So it might be the case in a weird way that LLMs and AI are actually just gonna be much better at the scientific method, which is like kind of human thought written down than it is going to be at understanding biology.」这是本期最锋利的一句——**科学方法本质上是「写下来的人类思维」，而模拟完整细胞不是。**

2. **药物研发失败不是因为人蠢，是因为模型不对**。原话：「Drug discovery is bad, not because people are idiots. It's bad because we have bad models.」这里的 "models" 是双关——既指生物模型（细胞/器官/环境到底是什么），也指科学模型（我们对生物的理解）。

3. **生物学的复杂度是涌现性的，无法用单一层级解释**。「There's a complexity of that disease that's kind of more emergent, whether it's more in a cell or more in a body or an organ, or maybe it's the whole body, right? Like, or maybe it's even the environment.」哪一层才是正确的，研究者事先不知道。

4. **「如果我有一个装在盘子里的抑郁症，CRISPR 库里跑一遍就解决了」——这不是真的**。这是对「把疾病还原成靶点」的乐观还原论的直接反驳。

5. **Octant Bio 的定位：造「科学工厂」而非做单一湿实验**。团队策略是先把 agentic loop（智能体循环）跑通，把工厂建好，再让人去做真正有价值的实验。

6. **人才策略值得注意**：Octant 让员工「go do your own thing」——前员工 Michael 创办了 Cursor 系的 Sphinx，后被 Benchling 收购；下一位软件工程师 Nicholas 也是离职创业。Swyx 的解读是「接下来一年这些人都会后经济化（post-economic）」。

7. **他们真正想解决的问题被明确定义为通用问题**：如何解决「需要大量迭代和下注的长延迟科学问题」。这是当下 agentic 科研最真实的瓶颈——不是模型不够聪明，而是科学验证的迭代周期太长。

8. **招募方式很直接**：「DM me on Twitter.」

---

## 对 Hermes 工作流的直接启示

- **「模型不对」这句话有普适性**：当 agent 在一个复杂系统上持续失败，先质疑自己的建模方式（数据边界、身份上下文、可验证锚点），而不是先加推理预算。
- **agentic loop 的瓶颈是迭代周期，不是单次质量**：这与 Hermes 自身的教训一致——早报内容抓取成功（15 builder / 26 推文）但投递通道断掉，等于整个闭环为零。**链路里的任一环不通，产出量再大也是零。**
- **「可信身份」是科学方法的前置条件**：OC 数字分身连续多天因缺少可验证的 `bridge_context.senderId` 而按安全边界正确拒绝执行——这与本期「模型不对则结论不对」是同一个结构。

---

## 原始链接

- https://www.youtube.com/watch?v=lOqm7UGEbwo
