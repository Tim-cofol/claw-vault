# 2026-12-31 播客笔记｜Latent Space《The Future of Computing Is a Conversation — Kwindla Hultman Kramer, Deepgram》

- 归档时间：2026-12-31（Orca `AI Builders 每日早报` 自动归档）
- 节目：Latent Space（`@LatentSpacePod`）
- 嘉宾：Kwindla Hultman Kramer（Daily / Pipecat 创始人，刚随并购出任 Deepgram Head of Open Source）
- Feed 标题：`The Future of Computing Is a Conversation — Kwindla Hultman Kramer, Deepgram`
- YouTube 单集标题：`What Comes After Apps? The 5 Primitives of AI-Native Software — Deepgram’s Kwindla Kramer`
- 发布时间：`2026-12-29T21:57:06.000Z`（北京时间 `2026-12-30 05:57`）
- 单集链接（经 YouTube Atom feed 反查补全）：https://www.youtube.com/watch?v=Qsw8ZwEOick
- Feed 原始频道页：https://www.youtube.com/@LatentSpacePod
- 逐字稿：`podcast-transcript.txt`（88,355 字符 / 985 行）
- 来源：`https://raw.githubusercontent.com/zarazhangrui/follow-builders/main/feed-podcasts.json`（`generatedAt: 2026-12-30T06:28:56.654Z`）

## 核心要点

- **并购与开源承诺**：Deepgram（YC W2016 同批，累计约 600 亿次转写请求、约 150 人 GTM 团队）收购 Daily；Pipecat 保持开源与厂商中立，并筹建独立的 **Pipecat Foundation**（含竞争对手的技术指导委员会）治理 PR 与标准。
- **生产现实**：企业级语音是 VC 眼中仅次于 coding agent 的第二大变现增长场景（Pipecat 约 200 个插件、400+ 贡献者）；但因推理模型延迟过高，GPT-4.1 仍是生产语音主力模型，行业加速转向开源中型模型后训练（如 Nemotron 3 / Gemma）。
- **端到端 speech-to-speech 现状**：指令遵循、工具调用准确率、延迟、成本、可观测性、灵活性 6 项均暂不及工程化多模型管道；通用公开 benchmark 往往只是在测模拟器（sim）而非模型本身。
- **非阻塞实时架构与新标准 RCS**：永远不阻塞主语音循环，在 RTVI 之外推出 **Real-Time Context Standard（RCS）** 跨异构模型共享实时上下文（如背景噪音/救护车、低置信度转写、异步推理结果）。语音生态比文本 agent 早 1~1.5 年实践了异步非阻塞 compaction 和并行子 agent。
- **AI 原生软件 5 大原语**：无处不在的语音、子 agent（并行推理循环）、超长上下文、持续学习、生成式 UI。
- **本地统一内存推理调度**：在 DGX Spark 等设备上，内存带宽是瓶颈；可将 TTS 放 CPU（Gradium Phonon），优先极速 prefill 首句 LLM 输出，按语速慢速生成后续 token。
- **三条模型研究路线**：① 端到端 speech-to-speech；② 开源权重中型 LLM（30B dense / ~110B MoE）后训练去思考化；③ 音频入 → 文本出（如逐字稿音译作 ServiceNow「Opriel」的开源模型）。

## 已知限制

- 逐字稿来自自动转写，未经人工校对，部分人名与模型名存在 ASR 音译误差（如 `Quinla Cramer`、`PipeCat`、`Opriel`、`GEV/Jev`、`Phone LLM` 等），引用专有名词前建议二次核验原视频。
- 同批早报正文见 `30-Resources/AI-Builders 早报素材/2026-12-31 早报素材/digest.md`。
