# Awesome Unified Multimodal Models · 统一多模态理解与生成

给模型看一张照片，它能解释图里发生了什么，按要求修改照片，再把改好的图放进回答里吗？这里收录既能理解多模态输入，又能生成图像、视频或音频的模型。

> [!IMPORTANT]
> **每周更新。** 每周一由 AI 助手核对新增论文、发表渠道、作者代码和模型权重，核实后直接更新公开目录。[查看最近更新](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/commits/main/)

[English](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [按架构找论文](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog) · [代码与权重](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/resources) · [模型发布](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases) · [评测导航](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/benchmarks)

<!-- catalog:start -->

## 按架构找论文

**87 篇模型论文** · 77 篇有作者代码 · 73 篇有模型权重 · 2026-11-30

| 架构方向 | 论文数 | 阅读问题 |
| :--- | :--- | :--- |
| [离散视觉词元](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-token) | 37 | 模型怎样用自回归或掩码预测读写视觉词元？ |
| [连续视觉表征与混合架构](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-hybrid) | 21 | 文本预测和视觉生成怎样在不同目标或专家分支之间共享上下文？ |
| [跨模态联合扩散与流模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-diffusion) | 4 | 当图像和文字都由去噪或流模型生成时，怎样实现跨模态条件生成？ |
| [语言模型与生成解码器](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-modular) | 18 | 语言模型把什么表征传给专用解码器来还原图像或其他模态？ |
| [语音与实时多模态对话](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-speech) | 7 | 模型如何听懂声音、感知场景并生成语音回答？ |

**按模态或任务**　[图像](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-image) · [视频](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-video) · [音频与语音](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-audio) · [交错序列](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-interleaved) · [编辑](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-editing)

**按首次公开年份**　[2026](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2026) · [2025](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2025) · [2024](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2024) · [2023](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2023) · [2022](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2022)

## 近期值得读

| 模型 | 发表渠道 | 读什么 |
| :--- | :--- | :--- |
| [CoRe](https://arxiv.org/abs/2611.31397) | arXiv 2026 | 在用于理解的上下文表示空间中，通过连续流生成文本和图像。 |
| [RynnUnify](https://arxiv.org/abs/2610.32965) | arXiv 2026 | 交错生成语言推理与预测视频片段，用来规划动作并推演视觉结果。 |
| [UniAR](https://arxiv.org/abs/2606.18249) | [ICML 2026](https://proceedings.mlr.press/v306/peng26k.html) | 共享离散视觉 tokenizer，使自回归模型能直接读取自己生成的图像编码。 |

<!-- catalog:end -->

## 从哪里开始读

| 想解决的问题 | 建议入口 |
| :--- | :--- |
| 生成图片时，模型到底在预测什么？ | 对照读 [Chameleon](https://arxiv.org/abs/2405.09818) 和 [Transfusion](https://arxiv.org/abs/2408.11039)。前者预测离散图像词元，后者在连续图像表征上做扩散，同时按词元预测文本。 |
| 怎样用同一套权重先看图、再改图？ | 从 [BAGEL](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT) 开始，让模型先回答关于原图的问题，再修改其中一个对象。想把这个实验扩展到视频，可以看 [Lance](https://huggingface.co/bytedance-research/Lance)。 |
| 哪些模型能边写边画，哪些能开口回答？ | 图文交错输出看 [Emu3.5 通用版权重](https://huggingface.co/BAAI/Emu3.5)。给一段视频、用语音回答其中的问题，可以试 [Qwen2.5-Omni](https://github.com/QwenLM/Qwen2.5-Omni)。 |
| 怎么测出理解和生成确实用到了一起？ | [MME-Unify](https://github.com/MME-Benchmarks/MME-Unify) 提供两者联合的任务。[UniM](https://any2any-mllm.github.io/unim/) 还会检查交错回答的模态顺序，以及文字与生成内容能否连贯衔接。 |

系统梳理这个方向可以读 [Findings of ACL 综述](https://aclanthology.org/2026.findings-acl.1853/)。想比较开放权重和闭源模型，可查[模型发布页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases)，其中注明了各版本能输入、输出什么，以及公开权重与论文演示的差异。

[补充论文或纠错](../../CONTRIBUTING.md) · [目录数据](../../data/catalog.json)
