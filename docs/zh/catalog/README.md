# 按架构找论文

[English](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [Releases / 模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases) · [Benchmarks / 评测](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/benchmarks)

每篇论文按主要设计归入一个架构方向，也可以按多种模态交叉查找。

| 架构方向 | 论文数 | 阅读问题 |
| :--- | :--- | :--- |
| [离散视觉词元](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-token) | 37 | 模型怎样用自回归或掩码预测读写视觉词元？ |
| [连续视觉表征与混合架构](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-hybrid) | 21 | 文本预测和视觉生成怎样在不同目标或专家分支之间共享上下文？ |
| [跨模态联合扩散与流模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-diffusion) | 4 | 当图像和文字都由去噪或流模型生成时，怎样实现跨模态条件生成？ |
| [语言模型与生成解码器](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-modular) | 18 | 语言模型把什么表征传给专用解码器来还原图像或其他模态？ |
| [语音与实时多模态对话](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-speech) | 7 | 模型如何听懂声音、感知场景并生成语音回答？ |

**按模态或任务**　[图像](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-image) · [视频](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-video) · [音频与语音](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-audio) · [交错序列](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-interleaved) · [编辑](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-editing)

**按首次公开年份**　[2026](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2026) · [2025](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2025) · [2024](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2024) · [2023](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2023) · [2022](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2022)

<a id="family-token"></a>

## 离散视觉词元

模型怎样用自回归或掩码预测读写视觉词元？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [Intern Lumina U2: A Multi-Codebook Diffusion Large Language Model for Omni-Visual Understanding and Image Generation](https://arxiv.org/abs/2610.20818) | arXiv 2026 | [代码](https://github.com/InternLM/InternLumina-U2) · [权重](https://huggingface.co/internlm/InternLumina-U2) |
| [Argus-Unified: Towards A Compact and Economical Unified Model for Image Understanding and Generation](https://arxiv.org/abs/2607.25527) | arXiv 2026 | — |
| [Unified Multimodal Autoregressive Modeling with Shared Context-Visual Tokenizer is Key to Unification](https://arxiv.org/abs/2606.18249) | [ICML 2026](https://proceedings.mlr.press/v306/peng26k.html) | [代码](https://github.com/ShareLab-SII/UniAR) · [权重](https://huggingface.co/ShareLab-SII/UniAR-RL) |
| [LLaDA2.0-Uni: Unifying Multimodal Understanding and Generation with Diffusion Large Language Model](https://arxiv.org/abs/2604.20796) | arXiv 2026 | [代码](https://github.com/inclusionAI/LLaDA2.0-Uni) · [权重](https://huggingface.co/inclusionAI/LLaDA2.0-Uni) |
| [Dynin-Omni: Omnimodal Unified Large Diffusion Language Model](https://arxiv.org/abs/2604.00007) | arXiv 2026 | [代码](https://github.com/AIDASLab/Dynin-Omni) · [权重](https://huggingface.co/snu-aidas/Dynin-Omni) |
| [LongCat-Next: Lexicalizing Modalities as Discrete Tokens](https://arxiv.org/abs/2603.27538) | arXiv 2026 | [代码](https://github.com/meituan-longcat/LongCat-Next) · [权重](https://huggingface.co/meituan-longcat/LongCat-Next) |
| [Kelix Technical Report](https://arxiv.org/abs/2602.09843) | arXiv 2026 | [代码](https://github.com/Kuaishou-OneRec/Kelix) · [权重](https://huggingface.co/OpenOneRec/Kelix-SFT) |
| [Emu3.5: Native Multimodal Models are World Learners](https://arxiv.org/abs/2510.26583) | arXiv 2025 | [代码](https://github.com/baaivision/Emu3.5) · [权重](https://huggingface.co/BAAI/Emu3.5) |
| [FUDOKI: Discrete Flow-based Unified Understanding and Generation via Kinetic-Optimal Velocities](https://arxiv.org/abs/2505.20147) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/74e9002aef14078b3a6346129990763f-Abstract-Conference.html) | [代码](https://github.com/fudoki-hku/FUDOKI) · [权重](https://huggingface.co/LucasJinWang/FUDOKI) |
| [MMaDA: Multimodal Large Diffusion Language Models](https://arxiv.org/abs/2505.15809) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/caa934a507a952698d54efb24845fc4b-Abstract-Conference.html) | [代码](https://github.com/Gen-Verse/MMaDA) · [权重](https://huggingface.co/Gen-Verse/MMaDA-8B-MixCoT) |
| [UniToken: Harmonizing Multimodal Understanding and Generation through Unified Visual Encoding](https://arxiv.org/abs/2504.04423) | [CVPR 2025 Workshop (MMFM)](https://openaccess.thecvf.com/content/CVPR2025W/MMFM/html/Jiao_UniToken_Harmonizing_Multimodal_Understanding_and_Generation_through_Unified_Visual_Encoding_CVPRW_2025_paper.html) | [代码](https://github.com/SxJyJay/UniToken) · [权重](https://huggingface.co/OceanJay/UniToken-AnyRes-StageII) |
| [ILLUME+: Illuminating Unified MLLM with Dual Visual Tokenization and Diffusion Refinement](https://arxiv.org/abs/2504.01934) | [CVPR 2026 (author-reported)](https://github.com/illume-unified-mllm/ILLUME_plus) | [代码](https://github.com/illume-unified-mllm/ILLUME_plus) · [权重](https://huggingface.co/ILLUME-MLLM/illume_plus-qwen2_5-7b-hf) |
| [OmniMamba: Efficient and Unified Multimodal Understanding and Generation via State Space Models](https://arxiv.org/abs/2503.08686) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4317) | [代码](https://github.com/hustvl/OmniMamba) · [权重](https://huggingface.co/hustvl/OmniMamba) |
| [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://arxiv.org/abs/2501.17811) | arXiv 2025 | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/Janus-Pro-7B) |
| [ILLUME: Illuminating Your LLMs to See, Draw, and Self-Enhance](https://arxiv.org/abs/2412.06673) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_ILLUME_Illuminating_Your_LLMs_to_See_Draw_and_Self-Enhance_ICCV_2025_paper.html) | — |
| [Liquid: Language Models are Scalable and Unified Multi-modal Generators](https://arxiv.org/abs/2412.04332) | [IJCV 2026](https://doi.org/10.1007/s11263-025-02639-5) | [代码](https://github.com/FoundationVision/Liquid) · [权重](https://huggingface.co/Junfeng5/Liquid_V1_7B) |
| [Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2410.13848) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Janus_Decoupling_Visual_Encoding_for_Unified_Multimodal_Understanding_and_Generation_CVPR_2025_paper.html) | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/Janus-1.3B) |
| [Emu3: Next-Token Prediction is All You Need](https://arxiv.org/abs/2409.18869) | [Nature 2026](https://www.nature.com/articles/s41586-025-10041-x) | [代码](https://github.com/baaivision/Emu3) · [权重](https://huggingface.co/collections/BAAI/emu3-66f4e64f70850ff358a2e60f) |
| [VILA-U: a Unified Foundation Model Integrating Visual Understanding and Generation](https://arxiv.org/abs/2409.04429) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e9e140df6de01afb672cb859d203c307-Abstract-Conference.html) | [代码](https://github.com/mit-han-lab/vila-u) · [权重](https://huggingface.co/mit-han-lab/vila-u-7b-256) |
| [Show-o: One Single Transformer to Unify Multimodal Understanding and Generation](https://arxiv.org/abs/2408.12528) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45f0d179ef7e10eb7366550cd4e574ae-Abstract-Conference.html) | [代码](https://github.com/showlab/Show-o) · [权重](https://huggingface.co/showlab/show-o-512x512) |
| [Lumina-mGPT: Illuminate Flexible Photorealistic Text-to-Image Generation with Multimodal Generative Pretraining](https://arxiv.org/abs/2408.02657) | [IJCV 2026](https://doi.org/10.1007/s11263-026-02795-2) | [代码](https://github.com/Alpha-VLLM/Lumina-mGPT) · [权重](https://huggingface.co/Alpha-VLLM/Lumina-mGPT-7B-768-Omni) |
| [ANOLE: An Open, Autoregressive, Native Large Multimodal Models for Interleaved Image-Text Generation](https://arxiv.org/abs/2407.06135) | arXiv 2024 | [代码](https://github.com/GAIR-NLP/anole) · [权重](https://huggingface.co/GAIR/Anole-7b-v0.1) |
| [4M-21: An Any-to-Any Vision Model for Tens of Tasks and Modalities](https://arxiv.org/abs/2406.09406) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/71883294314045d60c900113a359934b-Abstract-Conference.html) | [代码](https://github.com/apple/ml-4m) · [权重](https://huggingface.co/EPFL-VILAB/4M-21_L) |
| [Chameleon: Mixed-Modal Early-Fusion Foundation Models](https://arxiv.org/abs/2405.09818) | arXiv 2024 | [代码](https://github.com/facebookresearch/chameleon) · [权重](https://huggingface.co/facebook/chameleon-7b) |
| [AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling](https://arxiv.org/abs/2402.12226) | [ACL 2024](https://aclanthology.org/2024.acl-long.521/) | [代码](https://github.com/OpenMOSS/AnyGPT) · [权重](https://huggingface.co/fnlp/AnyGPT-chat) |
| [World Model on Million-Length Video And Language With Blockwise RingAttention](https://arxiv.org/abs/2402.08268) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/71859ac75d53879d9bbd2f4b77b59929-Abstract-Conference.html) | [代码](https://github.com/LargeWorldModel/LWM) · [权重](https://huggingface.co/LargeWorldModel/LWM-1M-Jax) |
| [Video-LaVIT: Unified Video-Language Pre-training with Decoupled Visual-Motional Tokenization](https://arxiv.org/abs/2402.03161) | [ICML 2024](https://proceedings.mlr.press/v235/jin24f.html) | [代码](https://github.com/jy0205/LaVIT/tree/main/VideoLaVIT) · [权重](https://huggingface.co/rain1011/Video-LaVIT-v1) |
| [Unified-IO 2: Scaling Autoregressive Multimodal Models with Vision, Language, Audio, and Action](https://arxiv.org/abs/2312.17172) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Lu_Unified-IO_2_Scaling_Autoregressive_Multimodal_Models_with_Vision_Language_Audio_CVPR_2024_paper.html) | [代码](https://github.com/allenai/unified-io-2) · [权重](https://github.com/allenai/unified-io-2#checkpoints) |
| [4M: Massively Multimodal Masked Modeling](https://arxiv.org/abs/2312.06647) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/b6446566965fa38e183650728ab70318-Abstract-Conference.html) | [代码](https://github.com/apple/ml-4m) · [权重](https://huggingface.co/EPFL-VILAB/4M-7_B_CC12M) |
| [Making LLaMA SEE and Draw with SEED Tokenizer](https://arxiv.org/abs/2310.01218) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/97011c648eda678424f9292dadeae72e-Abstract-Conference.html) | [代码](https://github.com/AILab-CVC/SEED) · [权重](https://huggingface.co/AILab-CVC/seed-llama-8b-sft) |
| [Unified Language-Vision Pretraining in LLM with Dynamic Discrete Visual Tokenization](https://arxiv.org/abs/2309.04669) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/e1762b64958760f7bfabe3a7062d007f-Abstract-Conference.html) | [代码](https://github.com/jy0205/LaVIT/tree/main/LaVIT) · [权重](https://huggingface.co/rain1011/LaVIT-7B-v2) |
| [Scaling Autoregressive Multi-Modal Models: Pretraining and Instruction Tuning](https://arxiv.org/abs/2309.02591) | arXiv 2023 | — |
| [UnIVAL: Unified Model for Image, Video, Audio and Language Tasks](https://arxiv.org/abs/2307.16184) | [TMLR 2023](https://openreview.net/forum?id=4uflhObpcp) | [代码](https://github.com/mshukor/UnIVAL) · [权重](https://data.isir.upmc.fr/unival/models/unival_s2_hs/) |
| [Retrieval-Augmented Multimodal Language Modeling](https://arxiv.org/abs/2211.12561) | [ICML 2023](https://proceedings.mlr.press/v202/yasunaga23a.html) | — |
| [Unified-IO: A Unified Model for Vision, Language, and Multi-Modal Tasks](https://arxiv.org/abs/2206.08916) | [ICLR 2023](https://openreview.net/forum?id=E01k9048soZ) | [代码](https://github.com/allenai/unified-io-inference) · [权重](https://github.com/allenai/unified-io-inference#model-weights) |
| [OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework](https://arxiv.org/abs/2202.03052) | [ICML 2022](https://proceedings.mlr.press/v162/wang22al.html) | [代码](https://github.com/OFA-Sys/OFA) · [权重](https://huggingface.co/OFA-Sys/ofa-base) |
| [CM3: A Causal Masked Multimodal Model of the Internet](https://arxiv.org/abs/2201.07520) | arXiv 2022 | — |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **Intern Lumina U2** — 以离散扩散建模多码本视觉 token，可读取图像、视频与三维输入，并生成或编辑图像。
- **Argus-Unified** — 复用冻结的视觉编码器，取连续特征做理解，并学习离散编码来生成图像。
- **UniAR** — 共享离散视觉 tokenizer，使自回归模型能直接读取自己生成的图像编码。
- **LLaDA2.0-Uni** — 在文本与离散视觉编码上执行块级掩码扩散，再用扩散解码器重建图像。
- **Dynin-Omni** — 用共享的掩码扩散骨干读取文本、图像、视频和语音，并交错生成文本、图像和语音。
- **LongCat-Next** — 将视觉和音频编码为离散单元，与文本一起用同一自回归目标建模。
- **Kelix** — 以离散视觉编码与下一 token 预测统一多模态理解和文生图。
- **Emu3.5** — 用视频帧与文字的交错序列做下一 token 预训练，可生成图文步骤、故事并编辑图像。通用版权重支持图文混合输出。
- **FUDOKI** — 在双向上下文中用离散流匹配反复修订文字和图像 token，用于视觉理解与图像生成。
- **MMaDA** — 用同一离散扩散目标预测文字和图像 token，再通过混合思维链微调与 UniGRPO 训练推理和生成能力。
- **UniToken** — 把离散图像 token 和连续视觉特征送入同一自回归模型，在理解与生成中兼顾语义和细节。
- **ILLUME+** — 双重视觉分词同时保留语义与纹理，服务图像理解、生成和编辑，再由扩散解码器细化图像。
- **OmniMamba** — 用 Mamba-2 状态空间骨干预测文字和图像 token，并以分开的词表和任务专用低秩适配器支持理解与生成。
- **Janus-Pro** — 沿用 Janus 的双视觉编码器，分别服务于理解和图像 token 生成，并扩充训练数据。作者发布了 1B 和 7B 两种规模。
- **ILLUME** — 在统一词元预测模型中加入自评任务，判断自己生成的图像是否与文字描述一致。
- **Liquid** — 将文本和离散图像编码置于共享词表，使因果语言模型可以联合学习视觉理解与图像生成。
- **Janus** — 为理解与生成采用各自的视觉编码路径，随后由同一自回归 Transformer 处理。
- **Emu3** — 用下一词元预测建模文字、图像与视频。公开的 Stage1 能看图描述和生图，另有独立的 Chat 和 Gen 版本。
- **VILA-U** — 用统一视觉编码器产生离散词元，自回归完成图像与视频的理解和生成。
- **Show-o** — 同一 Transformer 以自回归方式生成文字，以离散扩散生成或补全图像，也可输出交错图文。
- **Lumina-mGPT** — 渐进式微调支持多种图像分辨率。Omni 权重让同一个自回归模型兼顾视觉问答与条件图像生成。
- **Anole** — 微调 Chameleon 输出层中与图像有关的参数，使公开模型能在同一序列内交替生成文本与图像词元。
- **4M-21** — 将多模态掩码建模扩展到人体姿态、实例掩码、特征图与调色板，使这些表示都可参与可控生成。
- **Chameleon** — 论文展示了图像与文字词元的交错读写。Meta 发布的权重支持图像输入，输出仅限文字。
- **AnyGPT** — 各模态分词器把图像、语音和音乐转为离散序列，让语言模型能够像处理文字一样读取和生成它们。
- **LWM** — 用分块环形注意力处理长视频，并从离散视觉词元自回归生成图像和视频。
- **Video-LaVIT** — 将外观和运动分别编码成词元，使语言模型可以回答视频问题，也能根据文字或图像生成视频。
- **Unified-IO 2** — 用同一序列模型生成图像、音频、文字和动作，输入还支持视频。
- **4M** — 对多模态词元做掩码建模，给定部分模态即可预测图像、描述、几何或语义图。
- **SEED-LLaMA** — 因果图像分词器提供紧凑的语义编码，让 LLaMA 能读写交错的图文序列。
- **LaVIT** — 动态分词器根据图像内容调整离散词元数量，同一语言模型既可回答视觉问题，也能生成图像。
- **CM3Leon** — 在纯解码器模型上结合检索增强预训练和多任务指令微调，实现看图描述、图像生成和文字引导编辑。
- **UnIVAL** — 先用课程学习整合图像和视频任务，再用于音频描述、文生图等下游任务。
- **RA-CM3** — 检索图文示例作为 CM3 的上下文，用于生成图像描述或合成图像。
- **Unified-IO** — 同一编码器–解码器读取图像和文字，输出描述、类别标签、深度图或生成图像。
- **OFA** — 用同一个序列到序列模型预测词元，完成图像描述、视觉定位与文生图。
- **CM3** — 在含图文的网页上训练因果掩码模型，既能补全图文片段，也能零样本生成图像和描述。

</details>

<a id="family-hybrid"></a>

## 连续视觉表征与混合架构

文本预测和视觉生成怎样在不同目标或专家分支之间共享上下文？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [UniSpark: Exploring Hybrid Attention for Multimodal Understanding and Generation](https://arxiv.org/abs/2611.16517) | arXiv 2026 | — |
| [RynnUnify: Towards Unified Embodied Brain](https://arxiv.org/abs/2610.32965) | arXiv 2026 | [代码](https://github.com/alibaba-damo-academy/RynnUnify) · [权重](https://huggingface.co/Alibaba-DAMO-Academy/RynnUnify-Base) |
| [PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation](https://arxiv.org/abs/2609.38597) | arXiv 2026 | [代码](https://github.com/nv-tlabs/PixelUMM) · [权重](https://huggingface.co/nvidia/PixelUMM) |
| [SenseNova-U1.5: Towards Native Unified Visual Intelligence](https://arxiv.org/abs/2609.11929) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-U1) · [权重](https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT) |
| [Puffin-World: Scaling a Unified Multimodal Model with Native 3D World States](https://arxiv.org/abs/2609.04196) | arXiv 2026 | [代码](https://github.com/KangLiao929/Puffin/tree/main/Puffin-World) · [权重](https://huggingface.co/ACERobotics/Puffin-World) |
| [Vision as Unified Multimodal Generation](https://arxiv.org/abs/2607.06560) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-Vision) · [权重](https://huggingface.co/sensenova/SenseNova-Vision-7B-MoT) |
| [Rosetta: Composable Native Multimodal Pretraining](https://arxiv.org/abs/2607.00293) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151897) | [代码](https://github.com/Lxiangyue/Rosetta) · [权重](https://huggingface.co/tencent/Rosetta-inference) |
| [Illuminating Unified Multimodal Model for Free-form Interleaved Text-Image Generation](https://arxiv.org/abs/2606.30054) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4757) | [代码](https://github.com/ChonghuinanWang/ILLUME-X) · [权重](https://huggingface.co/ChonghuinanWang/ILLUME-X) |
| [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | arXiv 2026 | [代码](https://github.com/NVIDIA/cosmos-framework) · [权重](https://huggingface.co/nvidia/Cosmos3-Nano) |
| [Lance: Unified Multimodal Modeling by Multi-Task Synergy](https://arxiv.org/abs/2605.18678) | arXiv 2026 | [代码](https://github.com/bytedance/Lance) · [权重](https://huggingface.co/bytedance-research/Lance) |
| [SenseNova-U1: Unifying Multimodal Understanding and Generation with NEO-unify Architecture](https://arxiv.org/abs/2605.12500) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-U1) · [权重](https://huggingface.co/sensenova/SenseNova-U1-8B-MoT) |
| [Uni-ViGU: Towards Unified Video Generation and Understanding via A Diffusion-Based Video Generator](https://arxiv.org/abs/2604.08121) | arXiv 2026 | [代码](https://github.com/Fr0zenCrane/Uni-ViGU) · [权重](https://huggingface.co/Fr0zencr4nE/Uni-ViGU) |
| [TUNA: Taming Unified Visual Representations for Native Unified Multimodal Models](https://arxiv.org/abs/2512.02014) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_TUNA_Taming_Unified_Visual_Representations_for_Native_Unified_Multimodal_Models_CVPR_2026_paper.html) | [代码](https://github.com/facebookresearch/tuna-2) |
| [Skywork UniPic: Unified Autoregressive Modeling for Visual Understanding and Generation](https://arxiv.org/abs/2508.03320) | arXiv 2025 | [代码](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-1) · [权重](https://huggingface.co/Skywork/Skywork-UniPic-1.5B) |
| [Show-o2: Improved Native Unified Multimodal Models](https://arxiv.org/abs/2506.15564) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/43e8fd8b9581faa71a6a61602bc28435-Abstract-Conference.html) | [代码](https://github.com/showlab/Show-o) · [权重](https://huggingface.co/showlab/show-o2-7B-w-video-und) |
| [Emerging Properties in Unified Multimodal Pretraining](https://arxiv.org/abs/2505.14683) | arXiv 2025 | [代码](https://github.com/bytedance-seed/BAGEL) · [权重](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT) |
| [Mogao: An Omni Foundation Model for Interleaved Multi-Modal Generation](https://arxiv.org/abs/2505.05472) | arXiv 2025 | — |
| [Harmonizing Visual Representations for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2503.21979) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Harmonizing_Visual_Representations_for_Unified_Multimodal_Understanding_and_Generation_ICCV_2025_paper.html) | [代码](https://github.com/wusize/Harmon) · [权重](https://huggingface.co/wusize/Harmon-1_5B) |
| [LMFusion: Adapting Pretrained Language Models for Multimodal Generation](https://arxiv.org/abs/2412.15188) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d33b1148c6ee6bb3ea9f056ae3301e6-Abstract-Conference.html) | — |
| [JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2411.07975) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_JanusFlow_Harmonizing_Autoregression_and_Rectified_Flow_for_Unified_Multimodal_Understanding_CVPR_2025_paper.html) | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/JanusFlow-1.3B) |
| [Transfusion: Predict the Next Token and Diffuse Images with One Multi-Modal Model](https://arxiv.org/abs/2408.11039) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/12678c3948153f4bc391f51e2082bd6e-Abstract-Conference.html) | — |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **UniSpark** — 将全注意力与线性注意力结合，用于视觉问答、图像编辑和交错图文预测。
- **RynnUnify** — 交错生成语言推理与预测视频片段，用来规划动作并推演视觉结果。
- **PixelUMM** — 线性投影图像块和时空视频块用于理解，并通过像素空间流匹配生成视觉内容。
- **SenseNova-U1.5** — 在以图像块为输入的模型中蒸馏文字渲染、编辑和合成专家，并保留视觉理解能力。
- **Puffin-World** — 联合建模外观、深度与重力，解析空间结构并生成后续相机视角及其对应几何。
- **SenseNova-Vision** — 用文本、图像或混合输出来表示视觉任务，可直接生成分割和深度等稠密预测。
- **Rosetta** — 在共享专家外加入模态专属专家，引入图像生成能力时投影冲突梯度。
- **ILLUME-X** — 用变长图文序列训练模型，使它能在图文故事等任务中轮流写作和绘图。
- **Cosmos 3** — 通过混合 Transformer 联合处理和生成语言、图像、视频、音频及动作，用于具身任务。
- **Lance** — 以共享的多模态上下文从头训练两条专家分支，用于图像与视频的理解、生成和编辑。
- **SenseNova-U1** — 采用 NEO-unify 架构完成视觉理解、图像生成和图文交错回答。
- **Uni-ViGU** — 将视频的连续流匹配与文本的离散流匹配结合，为视频生成器加入理解能力。
- **Tuna** — 用同一连续图像与视频表征完成理解和生成。作者已公布推理代码，Tuna 权重在官方仓库仍列为待发布。
- **Skywork UniPic** — 1.5B 模型用 SigLIP2 做理解，用掩码自回归特征做合成，共享解码器完成生成与编辑。
- **Show-o2** — 文本头预测 token，流匹配头在共享的 3D VAE 空间生成图像或视频。链接指向进一步训练了视频理解的 7B 版本。
- **BAGEL** — 文字和图像专家共享注意力。交错预训练让模型既能回答图像问题，也能按指令编辑图像、预测下一帧。
- **Mogao** — 用双视觉编码器和交错位置编码衔接自回归文本生成与扩散图像生成，可续写图文交错序列。
- **Harmon** — 用掩码自回归图像编码器提供语义特征来回答问题，同时用这套视觉表征合成图像。
- **LMFusion** — 让冻结的文本模块与新训练的图像扩散模块共享注意力，使预训练语言模型可以读写交错图文。
- **JanusFlow** — 在同一语言模型架构内，自回归生成文字，并用整流流生成图像。
- **Transfusion** — 同一 Transformer 在混合序列中预测离散文本词元，并对连续图像块去噪。

</details>

<a id="family-diffusion"></a>

## 跨模态联合扩散与流模型

当图像和文字都由去噪或流模型生成时，怎样实现跨模态条件生成？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [CoRe: Jointly Learning Contextual Representations for Understanding and Generation](https://arxiv.org/abs/2611.31397) | arXiv 2026 | — |
| [Multimodal Flow: Unified Flow Modeling of Language and Vision in Embedding Spaces](https://arxiv.org/abs/2609.40362) | arXiv 2026 | [代码](https://github.com/hustvl/Multimodal-Flow) · [权重](https://huggingface.co/hustvl/Multimodal-Flow) |
| [One Transformer Fits All Distributions in Multi-Modal Diffusion at Scale](https://arxiv.org/abs/2303.06555) | [ICML 2023](https://proceedings.mlr.press/v202/bao23a.html) | [代码](https://github.com/thu-ml/unidiffuser) · [权重](https://huggingface.co/thu-ml/unidiffuser-v1) |
| [Versatile Diffusion: Text, Images and Variations All in One Diffusion Model](https://arxiv.org/abs/2211.08332) | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Xu_Versatile_Diffusion_Text_Images_and_Variations_All_in_One_Diffusion_ICCV_2023_paper.html) | [代码](https://github.com/SHI-Labs/Versatile-Diffusion) · [权重](https://huggingface.co/shi-labs/versatile-diffusion) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **CoRe** — 在用于理解的上下文表示空间中，通过连续流生成文本和图像。
- **Multimodal Flow** — 在文本与图像嵌入块上学习同一个连续流，用于视觉问答与图像生成。
- **UniDiffuser** — 分别控制文字与图像潜变量的噪声水平，让同一个扩散 Transformer 可以看图写描述、文生图，也能联合生成图文对。
- **Versatile Diffusion** — 在图像描述、文生图和同模态变体生成之间共享扩散网络的部分层。

</details>

<a id="family-modular"></a>

## 语言模型与生成解码器

语言模型把什么表征传给专用解码器来还原图像或其他模态？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [InternVL-U: Democratizing Unified Multimodal Models for Understanding, Reasoning, Generation and Editing](https://arxiv.org/abs/2603.09877) | arXiv 2026 | [代码](https://github.com/OpenGVLab/InternVL-U) · [权重](https://huggingface.co/InternVL-U/InternVL-U) |
| [Skywork UniPic 2.0: Building Kontext Model with Online RL for Unified Multimodal Model](https://arxiv.org/abs/2509.04548) | arXiv 2025 | [代码](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-2) · [权重](https://huggingface.co/Skywork/UniPic2-Metaquery-GRPO-9B) |
| [Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents](https://arxiv.org/abs/2508.05954) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/651516f9bc689d5508285f0784c0d90b-Abstract-Conference.html) | [代码](https://github.com/HL-hanlin/Bifrost-1) · [权重](https://huggingface.co/hanlincs/Bifrost-1) |
| [Ovis-U1 Technical Report](https://arxiv.org/abs/2506.23044) | arXiv 2025 | [代码](https://github.com/AIDC-AI/Ovis-U1) · [权重](https://huggingface.co/ATH-MaaS/Ovis-U1-3B) |
| [OmniGen2: Towards Instruction-Aligned Multimodal Generation](https://arxiv.org/abs/2506.18871) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_OmniGen2_Towards_Instruction-Aligned_Multimodal_Generation_CVPR_2026_paper.html) | [代码](https://github.com/VectorSpaceLab/OmniGen2) · [权重](https://huggingface.co/OmniGen2/OmniGen2) |
| [UniWorld-V1: High-Resolution Semantic Encoders for Unified Visual Understanding and Generation](https://arxiv.org/abs/2506.03147) | arXiv 2025 | [代码](https://github.com/PKU-YuanGroup/UniWorld) · [权重](https://huggingface.co/LanguageBind/UniWorld-V1) |
| [BLIP3-o: A Family of Fully Open Unified Multimodal Models-Architecture, Training and Dataset](https://arxiv.org/abs/2505.09568) | arXiv 2025 | [代码](https://github.com/JiuhaiChen/BLIP3o) · [权重](https://huggingface.co/BLIP3o/BLIP3o-Model-8B) |
| [Ming-Lite-Uni: Advancements in Unified Architecture for Natural Multimodal Interaction](https://arxiv.org/abs/2505.02471) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming/tree/Ming-Lite-Omni-Preview/Ming-unify) · [权重](https://huggingface.co/inclusionAI/Ming-Lite-Uni) |
| [Transfer between Modalities with MetaQueries](https://arxiv.org/abs/2504.06256) | arXiv 2025 | [代码](https://github.com/facebookresearch/metaquery) |
| [MetaMorph: Multimodal Understanding and Generation via Instruction Tuning](https://arxiv.org/abs/2412.14164) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Tong_MetaMorph_Multimodal_Understanding_and_Generation_via_Instruction_Tuning_ICCV_2025_paper.html) | [代码](https://github.com/facebookresearch/metamorph) |
| [SEED-X: Multimodal Models with Unified Multi-granularity Comprehension and Generation](https://arxiv.org/abs/2404.14396) | arXiv 2024 | [代码](https://github.com/AILab-CVC/SEED-X) · [权重](https://huggingface.co/AILab-CVC/seed-x-17b-instruct) |
| [MM-Interleaved: Interleaved Image-Text Generative Modeling via Multi-modal Feature Synchronizer](https://arxiv.org/abs/2401.10208) | arXiv 2024 | [代码](https://github.com/OpenGVLab/MM-Interleaved) · [权重](https://huggingface.co/OpenGVLab/MM-Interleaved/tree/main/mm_interleaved_pretrain) |
| [Generative Multimodal Models are In-Context Learners](https://arxiv.org/abs/2312.13286) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Sun_Generative_Multimodal_Models_are_In-Context_Learners_CVPR_2024_paper.html) | [代码](https://github.com/baaivision/Emu/tree/main/Emu2) · [权重](https://huggingface.co/BAAI/Emu2) |
| [CoDi-2: In-Context, Interleaved, and Interactive Any-to-Any Generation](https://arxiv.org/abs/2311.18775) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Tang_CoDi-2_In-Context_Interleaved_and_Interactive_Any-to-Any_Generation_CVPR_2024_paper.html) | [代码](https://github.com/microsoft/i-Code/tree/main/CoDi-2) |
| [DreamLLM: Synergistic Multimodal Comprehension and Creation](https://arxiv.org/abs/2309.11499) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html) | [代码](https://github.com/RunpeiDong/DreamLLM) · [权重](https://huggingface.co/collections/RunpeiDong/dreamllm-65fa8297e12a435e55e4b5ca) |
| [NExT-GPT: Any-to-Any Multimodal LLM](https://arxiv.org/abs/2309.05519) | [ICML 2024](https://proceedings.mlr.press/v235/wu24e.html) | [代码](https://github.com/NExT-GPT/NExT-GPT) · [权重](https://huggingface.co/ChocoWu/nextgpt_7b_tiva_v0) |
| [Emu: Generative Pretraining in Multimodality](https://arxiv.org/abs/2307.05222) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/34d5143080c89a7ce10932c8c5e1907f-Abstract-Conference.html) | [代码](https://github.com/baaivision/Emu/tree/main/Emu1) · [权重](https://huggingface.co/BAAI/Emu) |
| [Generating Images with Multimodal Language Models](https://arxiv.org/abs/2305.17216) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/43a69d143273bd8215578bde887bb552-Abstract-Conference.html) | [代码](https://github.com/kohjingyu/gill) · [权重](https://github.com/kohjingyu/gill/tree/main/checkpoints/gill_opt) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **InternVL-U** — 将承担理解的多模态语言模型与专用多模态扩散 Transformer 头结合，以生成和编辑图像。
- **Skywork UniPic 2.0** — MetaQuery 变体将视觉语言模型接到基于 SD3.5 的生成器。链接中的权重使用强化学习训练生成与编辑。
- **Bifrost-1** — 在多模态语言模型中加入视觉生成分支，预测图像块级 CLIP 特征，再由适配后的扩散解码器还原图像。
- **Ovis-U1** — 在 3B 模型中加入双向 token 细化模块和扩散解码器，联合训练视觉理解、文生图和编辑。
- **OmniGen2** — 分开的文本与图像解码路径保留语言模型的文字回答能力，同时支持指令编辑和参考图生成。
- **UniWorld** — 将冻结视觉语言模型和高分辨率语义编码器的特征送入流匹配生成器，支持图像操作、转换与合成。
- **BLIP3-o** — 先训练图像理解，再让扩散 Transformer 预测 CLIP 特征，最后将特征解码成图像。
- **Ming-Lite-Uni** — 用多尺度可学习查询连接冻结的多模态语言模型与可训练的扩散模型，支持图像生成和指令编辑。
- **MetaQueries** — 通过可学习查询读取冻结多模态语言模型的隐藏状态，为扩散解码器提供条件。发布资源包括训练代码和指令微调数据。
- **MetaMorph** — 指令微调同时预测词元和连续视觉特征，再由扩散解码器把视觉特征还原为图像。
- **SEED-X** — 适配不同宽高比的输入图像，用多粒度视觉表示兼顾语义生成与注重局部细节的编辑。
- **MM-Interleaved** — 在图文交错生成过程中，用特征同步模块把前面图像的细节传给文字和图像解码器。
- **Emu2** — 在交错的文字、图像和视频帧上扩大连续视觉表示的预测规模，可根据上下文示例生成图像。
- **CoDi-2** — 读取图像、音频和文字交错的指令，可按上下文示例变换图像或编辑音频。
- **DreamLLM** — 用可学习的视觉查询把语言模型连接到图像扩散解码器，支持理解和图文交错生成。
- **NExT-GPT** — 语言模型对齐多模态输入，再将输出信号送往独立的图像、视频和音频扩散解码器。
- **Emu** — 在同一序列中预测词元和连续视觉表示，可以回答视频问题，也能输出文字或图像。
- **GILL** — 给冻结的语言模型学习视觉输入和图像生成器的映射，使它能在对话中检索或生成图片。

</details>

<a id="family-speech"></a>

## 语音与实时多模态对话

模型如何听懂声音、感知场景并生成语音回答？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [HyperCLOVA X 8B Omni](https://arxiv.org/abs/2601.01792) | arXiv 2026 | [代码](https://github.com/NAVER-Cloud-HyperCLOVA-X/OmniServe) · [权重](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B) |
| [Qwen3-Omni Technical Report](https://arxiv.org/abs/2509.17765) | arXiv 2025 | [代码](https://github.com/QwenLM/Qwen3-Omni) · [权重](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| [Ming-Omni: A Unified Multimodal Model for Perception and Generation](https://arxiv.org/abs/2506.09344) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming/tree/v1.0) · [权重](https://huggingface.co/inclusionAI/Ming-Lite-Omni) |
| [Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215) | arXiv 2025 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [权重](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) |
| [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) | arXiv 2024 | [代码](https://github.com/kyutai-labs/moshi) · [权重](https://huggingface.co/collections/kyutai/moshi-v01-release-66eaeaf3302bef6bd9ad7acd) |
| [Spirit LM: Interleaved Spoken and Written Language Model](https://arxiv.org/abs/2402.05755) | [TACL 2025](https://aclanthology.org/2025.tacl-1.2/) | [代码](https://github.com/facebookresearch/spiritlm) · [权重](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) |
| [SpeechGPT: Empowering Large Language Models with Intrinsic Cross-Modal Conversational Abilities](https://arxiv.org/abs/2305.11000) | [Findings of EMNLP 2023](https://aclanthology.org/2023.findings-emnlp.1055/) | [代码](https://github.com/0nutation/SpeechGPT/tree/main/speechgpt) · [权重](https://huggingface.co/fnlp/SpeechGPT-7B-com) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **HyperCLOVA X 8B Omni** — 可读取图像、视频、语音和文本，并用文本、图像或语音回答。权重于 2025 年 12 月公开。
- **Qwen3-Omni** — 混合专家 Thinker–Talker 可接收文字、图像、音频和视频，Instruct 权重支持多语言文字与语音回复。
- **Ming-Omni** — 用模态专用路由接入共享语言模型，分别通过语音和图像解码器生成内容。链接中的 Lite 版可读入视频，输出文字、图像或语音。
- **Qwen2.5-Omni** — Thinker 读取文本、图像、音频和视频，Talker 利用隐藏状态流式生成语音，同时保留文字回答。
- **Moshi** — 用并行音频流分别表示用户和系统，实现可同时听和说的全双工语音对话。
- **Spirit LM** — 在词边界处交错排列语音和文字词元，增强版还使用表示音高与风格的词元。
- **SpeechGPT** — 把离散语音单元引入语言模型，再做跨模态指令微调，使其能听取口头提示并用语音作答。

</details>
