# Choosing a benchmark · 评测导航

[English home](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [Model releases / 模型发布](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases)

**Does understanding help generation?** A model can score well on visual questions and text-to-image prompts independently. To test whether it uses what it sees, give it an image and ask for an edit whose intended outcome requires interpreting the scene. To test interleaving, score the order and consistency of the returned text and media as well.

**理解能否帮助生成？** 可以要求模型看图后完成一项需要推断的编辑。例如给一张摆好棋子的棋盘，让它画出合法的下一步。对于图文交错回答，还要检查图片出现在第几步、与前后文字是否一致。

## Joint tasks · 联合任务

| Benchmark | What it measures | 阅读分数时留意 |
| :--- | :--- | :--- |
| **[MME-Unify](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d8308c2c45cf95bfebb736be377f0982-Abstract-Conference.html)** · ICLR 2026 · [Code](https://github.com/MME-Benchmarks/MME-Unify) | Separates understanding, generation and tasks that require the two to interact. | 看联合任务的分项，尤其是模型是否在生成时用到了输入中的视觉证据。 |
| **[UniM](https://openaccess.thecvf.com/content/CVPR2026/html/Li_UniM_A_Unified_Any-to-Any_Interleaved_Multimodal_Benchmark_CVPR_2026_paper.html)** · CVPR 2026 · [Project](https://any2any-mllm.github.io/unim/) | Interleaved responses across seven modalities. Scores content, response structure and cross-modal coherence. | 分开看内容质量、模态顺序和叙事连贯性。论文中的 UniMA 是可调用工具的系统，复现时应记录工具权限。 |
| **[IMUG-Bench](https://arxiv.org/abs/2606.09169)** · arXiv 2026 · [Evaluation code](https://github.com/ccccEsion/IMUG-Bench) | Tests multi-turn image–text dialogue: image and text inputs lead to textual answers, image generation, or editing, and some questions depend on a model’s earlier output. | 分开看文字回答与生成/编辑结果，并注明每个系统的 checkpoint 和外接生成器配置；这个评测不要求同一组权重，也不提供被测模型的权重。 |
| **[RealUnify](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_RealUnify_Do_Unified_Models_Truly_Benefit_from_Unification_A_Comprehensive_CVPR_2026_paper.html)** · CVPR 2026 | Tests both directions of interaction, including whether generating an intermediate view helps answer a question. | 注意任务方向：先理解再生成，以及先生成视觉中间结果再理解，考察的是不同能力。 |
| **[Unison](https://proceedings.mlr.press/v306/liu26dv.html)** · ICML 2026 · [Code](https://github.com/FudanCVL/Unison) | Scores joint tasks with a dedicated automatic judge. | 报告自动评审器版本，并对照人工判断分析典型失分样例。 |
| **[RISEBench](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fe79898dcf078ec54b6feeea10ebb751-Abstract-Datasets_and_Benchmarks_Track.html)** · NeurIPS 2025 · [Code](https://github.com/VisionXLab/RISEBench) | Edits where the system must infer the intended change from an image and an instruction. | 对照原图、指令和结果。局部改对了，还要看无关区域是否保留。 |

## One capability at a time · 单项能力

| Question | Resource | How to read it / 如何解读 |
| :--- | :--- | :--- |
| Can it read a diagram and answer a question? | **[MMMU](https://mmmu-benchmark.github.io/)** · CVPR 2024 · [Code](https://github.com/MMMU-Benchmark/MMMU) | Visual reasoning across academic subjects. 区分题目 split、是否允许外部工具、答案如何提取。 |
| Did it draw the right objects and bind their attributes? | **[GenEval](https://papers.neurips.cc/paper_files/paper/2023/hash/a3bf71c7c63f0c3bcb7ff67c67b1e7b1-Abstract-Datasets_and_Benchmarks.html)** · NeurIPS 2023 · [Code](https://github.com/djghosh13/geneval) | Object-focused text-to-image alignment. 注明评测器版本、每个提示词的采样数，以及是否重写提示词。 |
| Do identity and motion hold up across frames? | **[VBench](https://openaccess.thecvf.com/content/CVPR2024/html/Huang_VBench_Comprehensive_Benchmark_Suite_for_Video_Generative_Models_CVPR_2024_paper.html)** · CVPR 2024 · [Code](https://github.com/Vchitect/VBench) | Reports video quality along multiple dimensions. 结合主体一致性、运动和平滑度分项，记录分辨率、时长与帧率。 |
| Can a voice model listen while speaking? | **[Full-Duplex-Bench](https://arxiv.org/abs/2503.04721)** · [Code and benchmark versions](https://github.com/DanielLin94144/Full-Duplex-Bench) | Tests pauses, backchannels, turn transitions and interruptions. 注明评测版本，并区分流式播放与可边听边说。 |

For a unified-model result, record the checkpoint for each task. If the understanding row uses a chat checkpoint and the generation row uses a different one, readers need both names to reproduce the comparison.

报告统一模型结果时，请分别记下理解和生成所用的 checkpoint。若模型在两项任务中采用不同权重，应列出两者各自的名称。
