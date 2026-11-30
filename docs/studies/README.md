# Representation, training and reasoning · 视觉表征、训练与推理

[English](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [Releases / 模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases) · [Benchmarks / 评测](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/benchmarks)

These papers study components, training objectives or inference strategies. Each work appears once across this guide and the model catalog. 这里按研究问题收录论文，和主目录中的模型论文分别计数。

[Visual representations and tokenizers · 视觉表征与分词器](#study-representation) · [Training and transfer · 训练与能力迁移](#study-training) · [Interleaved reasoning and inference · 交错推理与推断](#study-reasoning)

<a id="study-representation"></a>

## Visual representations and tokenizers · 视觉表征与分词器

| Paper | Venue | Resources | Reading note · 阅读笔记 |
| :--- | :--- | :--- | :--- |
| [UniWeTok](https://arxiv.org/abs/2602.14178) | arXiv 2026 | — | Evaluates a binary visual tokenizer on question answering, synthesis and editing. Distillation and a generative prior train its visual codes.<br>通过蒸馏与生成先验训练二进制视觉分词器，并分别验证视觉问答、图像合成与编辑。 |
| [UAE (Prism Hypothesis)](https://arxiv.org/abs/2512.19693) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3637) | [Code](https://github.com/WeichenFan/UAE) · [Weights](https://huggingface.co/weepiess2383/UAE) | Studies how frequency content differs between semantic and pixel encoders, then learns a frequency-band modulator for unified autoencoding.<br>分析语义编码器和像素编码器的频谱差异，用频带调制联合保留语义结构与像素细节。 |
| [VTP](https://arxiv.org/abs/2512.13687) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3997) | [Code](https://github.com/MiniMax-AI/VTP) · [Weights](https://huggingface.co/MiniMaxAI/VTP-Large-f16d64) | Combines contrastive, self-supervised and reconstruction losses and studies how scaling tokenizer pretraining affects recognition and downstream generation.<br>联合优化图文对比、自监督和重建目标，考察扩大分词器预训练规模后，识别能力与下游生成质量如何变化。 |
| [AToken](https://arxiv.org/abs/2509.14476) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_AToken_A_Unified_Tokenizer_for_Vision_CVPR_2026_paper.html) | [Code](https://github.com/apple/ml-atoken) · [Weights](https://github.com/apple/ml-atoken#pretrained-models) | Maps images, video and 3D assets into a common latent space and tests both reconstruction and semantic tasks.<br>把图像、视频和三维内容编码到同一潜空间，分别评估重建质量与语义能力。 |
| [UniCode²](https://arxiv.org/abs/2506.20214) | arXiv 2025 | — | Anchors a learned codebook to a fixed vocabulary obtained by clustering image–text-aligned features, then evaluates recognition and synthesis.<br>先对图文对齐特征聚类形成固定词表，再用可训练码本细化表示，检验识别与生成效果。 |
| [Selftok](https://arxiv.org/abs/2505.07538) | arXiv 2025 | [Code](https://github.com/selftok-team/SelftokTokenizer) | The paper trains a visual language model on causal token sequences derived from reverse diffusion and tests policy gradients for image generation. The release covers the tokenizer and renderer.<br>用逆扩散构造有因果顺序的词元并训练理解与生成模型，再在视觉词元上尝试策略梯度；公开代码涵盖分词器与渲染器。 |
| [TokLIP](https://arxiv.org/abs/2505.05422) | arXiv 2025 | [Code](https://github.com/TencentARC/TokLIP) · [Weights](https://huggingface.co/TencentARC/TokLIP) | Adds semantic features to low-level quantized image codes while preserving the codes that the autoregressive generator predicts.<br>为低层量化图像码补入语义信息，同时保留自回归生成器要预测的离散编码。 |
| [DualToken](https://arxiv.org/abs/2503.14324) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0dbc636d5667a522cbfd92e7401ab704-Abstract-Conference.html) | [Code](https://github.com/songweii/DualToken) | Learns separate vocabularies for semantic content and visual detail, then evaluates the shared tokenizer on understanding and synthesis.<br>为高层语义和低层视觉细节分别建立词表，再用理解与合成任务评估同一分词器。 |
| [SemHiTok](https://arxiv.org/abs/2503.06764) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/49ffa271264808cf500ea528ed8ec9b3-Abstract-Conference.html) | — | Builds pixel sub-codebooks beneath a semantic codebook so fine details can be reconstructed while semantic codes remain stable.<br>在语义码本下建立像素子码本，在保持高层语义编码稳定的同时还原图像细节。 |
| [QLIP](https://arxiv.org/abs/2502.05178) | arXiv 2025 | [Code](https://github.com/NVlabs/QLIP) · [Weights](https://huggingface.co/nvidia/QLIP-B-16-256) | Balances image reconstruction with image–text alignment during tokenizer training, then tests the representation in a mixed-modality autoregressive model.<br>训练视觉分词器时平衡图像重建和图文对齐，再用混合模态自回归模型检验表征。 |
| [TokenFlow](https://arxiv.org/abs/2412.03069) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Qu_TokenFlow_Unified_Image_Tokenizer_for_Multimodal_Understanding_and_Generation_CVPR_2025_paper.html) | [Code](https://github.com/ByteVisionLab/TokenFlow) · [Weights](https://huggingface.co/collections/ByteVisionLab/tokenflow-674ebd443b616dff1a634178) | Shares a tokenizer across image understanding and synthesis. The authors release separate image-to-text and text-to-image checkpoints.<br>同一分词器服务于理解和合成。作者分别提供图生文和文生图任务权重。 |

<a id="study-training"></a>

## Training and transfer · 训练与能力迁移

| Paper | Venue | Resources | Reading note · 阅读笔记 |
| :--- | :--- | :--- | :--- |
| [UniMore](https://arxiv.org/abs/2611.08996) | arXiv 2026 | [Code](https://github.com/AIFrontierLab/TorchUMM/tree/main/src/umm/post_training/UniMore) · [Weights](https://huggingface.co/HuggingSelf/UniMore) | Pairs phrase-to-crop synthesis with ranking of detailed captions, then merges the two updates into one checkpoint.<br>同时训练短语到局部图像的合成和细粒度描述排序，再将两路更新合并为一套权重。 |
| [Prism](https://arxiv.org/abs/2611.06343) | arXiv 2026 | [Code](https://github.com/aliyun/qwen-dianjin/tree/master/DianJin-Prism) | Uses the reliability of text and image segments in self-generated rollouts to train understanding and generation jointly on BAGEL and SenseNova-U1.<br>利用模型自生成轨迹中文本与图像片段的可靠性，在 BAGEL 和 SenseNova-U1 上同时训练理解与生成。 |
| [FlowShift](https://arxiv.org/abs/2611.05451) | arXiv 2026 | — | Adapts a discrete unified model to predict continuous flow through latent projections and low-rank updates, evaluating image quality and retention of visual understanding.<br>用潜空间投影与低秩更新把离散统一模型改造成连续流生成器，同时评估生成质量和视觉理解保留程度。 |
| [Task-decoupled MoT](https://arxiv.org/abs/2609.01607) | arXiv 2026 | — | Controlled pixel-to-pixel experiments compare shared and task-specific computation, including a geometry task where synthesis and visual reasoning interact.<br>用受控的像素输入输出实验比较共享与任务专用计算，并验证几何任务中的合成与视觉推理如何配合。 |
| [Understanding–generation transfer](https://arxiv.org/abs/2607.04423) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3137) | — | Tests whether fine-tuning a unified model on visual questions transfers counting, spatial relations and text rendering into image generation. The paper compares multiple architectures.<br>在多种架构中验证视觉问答训练能否把计数、空间关系和文字能力迁移到图像生成。 |
| [Beyond Language Modeling](https://arxiv.org/abs/2603.03276) | [ICML 2026](https://proceedings.mlr.press/v306/tong26c.html) | — | Controls data and compute in Transfusion-style pretraining to study how spatial representations, expert routing and text–video mixtures affect understanding and visual prediction.<br>在受控数据与算力条件下，研究共享视觉表征、专家路由和图文视频配比对理解与视觉预测的影响。 |
| [UnifiedGRPO](https://arxiv.org/abs/2603.09538) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0850848de2a37c65a055bf489ba63480-Abstract-Conference.html) | [Code](https://github.com/LogosRoboticsGroup/UnifiedGRPO) | Optimizes an interleaved text–image trajectory with rewards for text relevance, visual alignment and output structure after mixed-task warm-up.<br>先在混合任务上预热，再用文本相关性、图文对齐和输出结构等奖励优化交错生成轨迹。 |
| [RecA](https://arxiv.org/abs/2509.07295) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c34ddd05eb089991f06f3c5dc36836e0-Abstract-Conference.html) | [Code](https://github.com/HorizonWind2004/reconstruction-alignment) · [Weights](https://huggingface.co/sanaka87/BAGEL-RecA) | A unified model reconstructs an image from its own understanding features during post-training. The authors apply the objective to several backbones and release tuned variants.<br>后训练时让统一模型从自己的理解特征重建输入图像；作者在多种架构上验证了这一目标并发布了相应权重。 |

<a id="study-reasoning"></a>

## Interleaved reasoning and inference · 交错推理与推断

| Paper | Venue | Resources | Reading note · 阅读笔记 |
| :--- | :--- | :--- | :--- |
| [SelfThinker](https://arxiv.org/abs/2610.40115) | arXiv 2026 | [Code](https://github.com/zhangquanchen/SelfThinker) · [Weights](https://huggingface.co/jankin123/SelfThinker-7B) | Samples helper images for visual reasoning and verifies them with the understanding branch. Useful images supervise both the generator and a text-answering student.<br>为视觉推理生成辅助图，并用理解分支验证。有效辅助图既监督生成器，也用于训练输出文字答案的学生模型。 |
| [UniT](https://arxiv.org/abs/2602.12279) | [CVPR 2026](https://ai.meta.com/research/publications/unit-unified-multimodal-chain-of-thought-test-time-scaling/) | — | Trains a unified model to alternate between visual and textual intermediate steps, then compares extending a trajectory with drawing more parallel samples.<br>训练模型交替生成视觉和文字中间步骤，再比较延长单条推理轨迹与增加并行采样的效果。 |
| [Uni-CoT](https://arxiv.org/abs/2508.05606) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1ae4999aefb509d75d8608e07280922c-Abstract-Conference.html) | [Code](https://github.com/Fr0zenCrane/UniCoT) · [Weights](https://huggingface.co/Fr0zencr4nE/UniCoT-7B-MoT) | A unified model plans a sequence of subtasks and then executes each one using interleaved images and text for reasoning, synthesis and editing.<br>将多模态推理拆为高层子任务规划和逐步执行，同一模型结合图文状态完成推理、生成和编辑。 |

## Surveys · 综述

For a taxonomy of architectures, objectives and representations, read [Towards Unified Multimodal Large Language Models](https://aclanthology.org/2026.findings-acl.1853/) (Findings of ACL 2026). For the vision–language literature, see [Unified Multimodal Understanding and Generation Models](https://arxiv.org/abs/2505.02567).
