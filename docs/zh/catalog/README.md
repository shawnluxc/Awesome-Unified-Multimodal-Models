# 按架构找论文

[English](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [Releases / 模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases) · [Benchmarks / 评测](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/benchmarks)

每篇论文按主要设计归入一个架构方向，也可以按多种模态交叉查找。

| 架构方向 | 论文数 | 阅读问题 |
| :--- | :--- | :--- |
| [离散视觉词元](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-token) | 63 | 模型怎样用自回归或掩码预测读写视觉词元？ |
| [连续视觉表征与混合架构](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-hybrid) | 47 | 文本预测和视觉生成怎样在不同目标或专家分支之间共享上下文？ |
| [跨模态联合扩散与流模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-diffusion) | 15 | 当图像和文字都由去噪或流模型生成时，怎样实现跨模态条件生成？ |
| [语言模型与生成解码器](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-modular) | 34 | 语言模型把什么表征传给专用解码器来还原图像或其他模态？ |
| [语音与实时多模态对话](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh/catalog#family-speech) | 32 | 模型如何听懂声音、感知场景并生成语音回答？ |

**按模态或任务**　[图像](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-image) · [视频](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-video) · [音频与语音](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-audio) · [交错序列](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-interleaved) · [编辑](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/modalities#tag-editing)

**按首次公开年份**　[2026](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2026) · [2025](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2025) · [2024](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2024) · [2023](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2023) · [2022](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2022) · [2021](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2021) · [2020](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/years#year-2020)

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
| [Omni-Diffusion: Unified Multimodal Understanding and Generation with Masked Discrete Diffusion](https://arxiv.org/abs/2603.06577) | [ICML 2026](https://proceedings.mlr.press/v306/li26dv.html) | [代码](https://github.com/VITA-MLLM/Omni-Diffusion) · [权重](https://huggingface.co/lijiang/Omni-Diffusion) |
| [The Design Space of Tri-Modal Masked Diffusion Models](https://arxiv.org/abs/2602.21472) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153185) | — |
| [Kelix Technical Report](https://arxiv.org/abs/2602.09843) | arXiv 2026 | [代码](https://github.com/Kuaishou-OneRec/Kelix) · [权重](https://huggingface.co/OpenOneRec/Kelix-SFT) |
| [Emu3.5: Native Multimodal Models are World Learners](https://arxiv.org/abs/2510.26583) | arXiv 2025 | [代码](https://github.com/baaivision/Emu3.5) · [权重](https://huggingface.co/BAAI/Emu3.5) |
| [Uni-X: Mitigating Modality Conflict with a Two-End-Separated Architecture for Unified Multimodal Models](https://arxiv.org/abs/2509.24365) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c8c7ae251c1d2241d0f1186ea90bf7c9-Abstract-Conference.html) | [代码](https://github.com/CURRENTF/Uni-X) · [权重](https://huggingface.co/JitaiHao/Uni-X-3B) |
| [OneCAT: Decoder-Only Auto-Regressive Model for Unified Understanding and Generation](https://arxiv.org/abs/2509.03498) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_OneCAT_Decoder-Only_Auto-Regressive_Model_for_Unified_Understanding_and_Generation_CVPR_2026_paper.html) | [代码](https://github.com/onecat-ai/OneCAT) · [权重](https://huggingface.co/onecat-ai/OneCAT-3B) |
| [X-Omni: Reinforcement Learning Makes Discrete Autoregressive Image Generative Models Great Again](https://arxiv.org/abs/2507.22058) | arXiv 2025 | [代码](https://github.com/X-Omni-Team/X-Omni) · [权重](https://huggingface.co/X-Omni/X-Omni-SFT) |
| [Lumina-mGPT 2.0: Stand-Alone AutoRegressive Image Modeling](https://arxiv.org/abs/2507.17801) | arXiv 2025 | [代码](https://github.com/Alpha-VLLM/Lumina-mGPT-2.0) · [权重](https://huggingface.co/Alpha-VLLM/Lumina-mGPT-2.0-Omni) |
| [Vision as a Dialect: Unifying Visual Understanding and Generation via Text-Aligned Representations](https://arxiv.org/abs/2506.18898) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e87b1e06be8c3594c810e8991e77ea40-Abstract-Conference.html) | [代码](https://github.com/csuhan/Tar) · [权重](https://huggingface.co/ByteDance-Seed/Tar-7B) |
| [UniFork: Exploring Modality Alignment for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2506.17202) | arXiv 2025 | [代码](https://github.com/tliby/UniFork) |
| [Pisces: An Auto-regressive Foundation Model for Image Understanding and Generation](https://arxiv.org/abs/2506.10395) | arXiv 2025 | — |
| [FUDOKI: Discrete Flow-based Unified Understanding and Generation via Kinetic-Optimal Velocities](https://arxiv.org/abs/2505.20147) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/74e9002aef14078b3a6346129990763f-Abstract-Conference.html) | [代码](https://github.com/fudoki-hku/FUDOKI) · [权重](https://huggingface.co/LucasJinWang/FUDOKI) |
| [MMaDA: Multimodal Large Diffusion Language Models](https://arxiv.org/abs/2505.15809) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/caa934a507a952698d54efb24845fc4b-Abstract-Conference.html) | [代码](https://github.com/Gen-Verse/MMaDA) · [权重](https://huggingface.co/Gen-Verse/MMaDA-8B-MixCoT) |
| [UniGen: Enhanced Training & Test-Time Strategies for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.14682) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/df871dd955ccec229d6d269a2248b4ed-Abstract-Conference.html) | [代码](https://github.com/apple-aiml-research/ml-unigen) |
| [Generative Multimodal Pretraining with Discrete Diffusion Timestep Tokens](https://arxiv.org/abs/2504.14666) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Pan_Generative_Multimodal_Pretraining_with_Discrete_Diffusion_Timestep_Tokens_CVPR_2025_paper.html) | [代码](https://github.com/selftok-team/SelftokTokenizer) |
| [UniToken: Harmonizing Multimodal Understanding and Generation through Unified Visual Encoding](https://arxiv.org/abs/2504.04423) | [CVPR 2025 Workshop (MMFM)](https://openaccess.thecvf.com/content/CVPR2025W/MMFM/html/Jiao_UniToken_Harmonizing_Multimodal_Understanding_and_Generation_through_Unified_Visual_Encoding_CVPRW_2025_paper.html) | [代码](https://github.com/SxJyJay/UniToken) · [权重](https://huggingface.co/OceanJay/UniToken-AnyRes-StageII) |
| [VARGPT-v1.1: Improve Visual Autoregressive Large Unified Model via Iterative Instruction Tuning and Reinforcement Learning](https://arxiv.org/abs/2504.02949) | arXiv 2025 | [代码](https://github.com/VARGPT-family/VARGPT-v1.1) · [权重](https://huggingface.co/VARGPT-family/VARGPT-v1.1-edit) |
| [ILLUME+: Illuminating Unified MLLM with Dual Visual Tokenization and Diffusion Refinement](https://arxiv.org/abs/2504.01934) | [CVPR 2026 (author-reported)](https://github.com/illume-unified-mllm/ILLUME_plus) | [代码](https://github.com/illume-unified-mllm/ILLUME_plus) · [权重](https://huggingface.co/ILLUME-MLLM/illume_plus-qwen2_5-7b-hf) |
| [UGen: Unified Autoregressive Multimodal Model with Progressive Vocabulary Learning](https://arxiv.org/abs/2503.21193) | arXiv 2025 | — |
| [OmniMamba: Efficient and Unified Multimodal Understanding and Generation via State Space Models](https://arxiv.org/abs/2503.08686) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4317) | [代码](https://github.com/hustvl/OmniMamba) · [权重](https://huggingface.co/hustvl/OmniMamba) |
| [UniTok: A Unified Tokenizer for Visual Generation and Understanding](https://arxiv.org/abs/2502.20321) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bbe04d329d531e8814f1199098bd8fb6-Abstract-Conference.html) | [代码](https://github.com/FoundationVision/UniTok) · [权重](https://huggingface.co/FoundationVision/unitok_mllm) |
| [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://arxiv.org/abs/2501.17811) | arXiv 2025 | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/Janus-Pro-7B) |
| [VARGPT: Unified Understanding and Generation in a Visual Autoregressive Multimodal Large Language Model](https://arxiv.org/abs/2501.12327) | arXiv 2025 | [代码](https://github.com/VARGPT-family/VARGPT) · [权重](https://huggingface.co/VARGPT-family/VARGPT_LLaVA-v1) |
| [SynerGen-VL: Towards Synergistic Image Understanding and Generation with Vision Experts and Token Folding](https://arxiv.org/abs/2412.09604) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_SynerGen-VL_Towards_Synergistic_Image_Understanding_and_Generation_with_Vision_Experts_CVPR_2025_paper.html) | — |
| [ILLUME: Illuminating Your LLMs to See, Draw, and Self-Enhance](https://arxiv.org/abs/2412.06673) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_ILLUME_Illuminating_Your_LLMs_to_See_Draw_and_Self-Enhance_ICCV_2025_paper.html) | — |
| [Liquid: Language Models are Scalable and Unified Multi-modal Generators](https://arxiv.org/abs/2412.04332) | [IJCV 2026](https://doi.org/10.1007/s11263-025-02639-5) | [代码](https://github.com/FoundationVision/Liquid) · [权重](https://huggingface.co/Junfeng5/Liquid_V1_7B) |
| [MUSE-VL: Modeling Unified VLM through Semantic Discrete Encoding](https://arxiv.org/abs/2411.17762) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Xie_MUSE-VL_Modeling_Unified_VLM_through_Semantic_Discrete_Encoding_ICCV_2025_paper.html) | — |
| [Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2410.13848) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Janus_Decoupling_Visual_Encoding_for_Unified_Multimodal_Understanding_and_Generation_CVPR_2025_paper.html) | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/Janus-1.3B) |
| [UniMuMo: Unified Text, Music and Motion Generation](https://arxiv.org/abs/2410.04534) | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/34752) | [代码](https://github.com/hanyangclarence/UniMuMo) · [权重](https://huggingface.co/ClarenceY/unimumo) |
| [Emu3: Next-Token Prediction is All You Need](https://arxiv.org/abs/2409.18869) | [Nature 2026](https://www.nature.com/articles/s41586-025-10041-x) | [代码](https://github.com/baaivision/Emu3) · [权重](https://huggingface.co/collections/BAAI/emu3-66f4e64f70850ff358a2e60f) |
| [MIO: A Foundation Model on Multimodal Tokens](https://arxiv.org/abs/2409.17692) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.255/) | [代码](https://github.com/MIO-Team/MIO) · [权重](https://huggingface.co/m-a-p/MIO-7B-Instruct) |
| [VILA-U: a Unified Foundation Model Integrating Visual Understanding and Generation](https://arxiv.org/abs/2409.04429) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e9e140df6de01afb672cb859d203c307-Abstract-Conference.html) | [代码](https://github.com/mit-han-lab/vila-u) · [权重](https://huggingface.co/mit-han-lab/vila-u-7b-256) |
| [Show-o: One Single Transformer to Unify Multimodal Understanding and Generation](https://arxiv.org/abs/2408.12528) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45f0d179ef7e10eb7366550cd4e574ae-Abstract-Conference.html) | [代码](https://github.com/showlab/Show-o) · [权重](https://huggingface.co/showlab/show-o-512x512) |
| [Lumina-mGPT: Illuminate Flexible Photorealistic Text-to-Image Generation with Multimodal Generative Pretraining](https://arxiv.org/abs/2408.02657) | [IJCV 2026](https://doi.org/10.1007/s11263-026-02795-2) | [代码](https://github.com/Alpha-VLLM/Lumina-mGPT) · [权重](https://huggingface.co/Alpha-VLLM/Lumina-mGPT-7B-768-Omni) |
| [ANOLE: An Open, Autoregressive, Native Large Multimodal Models for Interleaved Image-Text Generation](https://arxiv.org/abs/2407.06135) | arXiv 2024 | [代码](https://github.com/GAIR-NLP/anole) · [权重](https://huggingface.co/GAIR/Anole-7b-v0.1) |
| [4M-21: An Any-to-Any Vision Model for Tens of Tasks and Modalities](https://arxiv.org/abs/2406.09406) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/71883294314045d60c900113a359934b-Abstract-Conference.html) | [代码](https://github.com/apple/ml-4m) · [权重](https://huggingface.co/EPFL-VILAB/4M-21_L) |
| [Libra: Building Decoupled Vision System on Large Language Models](https://arxiv.org/abs/2405.10140) | [ICML 2024](https://proceedings.mlr.press/v235/xu24ab.html) | [代码](https://github.com/YifanXu74/Libra) · [权重](https://huggingface.co/YifanXu/libra-11b-base) |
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
| [Planting a SEED of Vision in Large Language Model](https://arxiv.org/abs/2307.08041) | arXiv 2023 | [代码](https://github.com/AILab-CVC/SEED/tree/v1) |
| [Retrieval-Augmented Multimodal Language Modeling](https://arxiv.org/abs/2211.12561) | [ICML 2023](https://proceedings.mlr.press/v202/yasunaga23a.html) | — |
| [Unified-IO: A Unified Model for Vision, Language, and Multi-Modal Tasks](https://arxiv.org/abs/2206.08916) | [ICLR 2023](https://openreview.net/forum?id=E01k9048soZ) | [代码](https://github.com/allenai/unified-io-inference) · [权重](https://github.com/allenai/unified-io-inference#model-weights) |
| [DU-VLG: Unifying Vision-and-Language Generation via Dual Sequence-to-Sequence Pre-training](https://arxiv.org/abs/2203.09052) | [Findings of ACL 2022](https://aclanthology.org/2022.findings-acl.201/) | — |
| [OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework](https://arxiv.org/abs/2202.03052) | [ICML 2022](https://proceedings.mlr.press/v162/wang22al.html) | [代码](https://github.com/OFA-Sys/OFA) · [权重](https://huggingface.co/OFA-Sys/ofa-base) |
| [CM3: A Causal Masked Multimodal Model of the Internet](https://arxiv.org/abs/2201.07520) | arXiv 2022 | — |
| [ERNIE-ViLG: Unified Generative Pre-training for Bidirectional Vision-Language Generation](https://arxiv.org/abs/2112.15283) | arXiv 2021 | — |
| [L-Verse: Bidirectional Generation Between Image and Text](https://arxiv.org/abs/2111.11133) | [CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Kim_L-Verse_Bidirectional_Generation_Between_Image_and_Text_CVPR_2022_paper.html) | — |
| [Unifying Multimodal Transformer for Bi-directional Image and Text Generation](https://arxiv.org/abs/2110.09753) | [ACM MM 2021 (Industrial Track)](https://2021.acmmm.org/documents/ACMMM21_Full_Technical_Program_18_4.pdf#page=31) | [代码](https://github.com/researchmm/generate-it) · [权重](https://huggingface.co/datasets/HYPJUDY/generate-it/tree/main/models/ours) |
| [X-LXMERT: Paint, Caption and Answer Questions with Multi-Modal Transformers](https://arxiv.org/abs/2009.11278) | [EMNLP 2020](https://aclanthology.org/2020.emnlp-main.707/) | [代码](https://github.com/allenai/x-lxmert) · [权重](https://github.com/allenai/x-lxmert#pretraining) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **Intern Lumina U2** — 以离散扩散建模多码本视觉 token，可读取图像、视频与三维输入，并生成或编辑图像。
- **Argus-Unified** — 复用冻结的视觉编码器，取连续特征做理解，并学习离散编码来生成图像。
- **UniAR** — 共享离散视觉 tokenizer，使自回归模型能直接读取自己生成的图像编码。
- **LLaDA2.0-Uni** — 在文本与离散视觉编码上执行块级掩码扩散，再用扩散解码器重建图像。
- **Dynin-Omni** — 用共享的掩码扩散骨干读取文本、图像、视频和语音，并交错生成文本、图像和语音。
- **LongCat-Next** — 将视觉和音频编码为离散单元，与文本一起用同一自回归目标建模。
- **Omni-Diffusion** — 在同一离散扩散模型中切换不同模态的掩码，从而读写文字、图像和语音。
- **Tri-modal masked diffusion** — 用一个掩码扩散模型在多模态词元序列上学习图像描述、文生图、语音识别和语音合成。
- **Kelix** — 以离散视觉编码与下一 token 预测统一多模态理解和文生图。
- **Emu3.5** — 用视频帧与文字的交错序列做下一 token 预训练，可生成图文步骤、故事并编辑图像。通用版权重支持图文混合输出。
- **Uni-X** — 视觉和文本在浅层及末层分别建模，在共享中间层对齐语义，用于看图回答与图像生成。
- **OneCAT** — 一个解码器结合模态专用专家和多尺度自回归预测，完成视觉问答、图像合成与编辑。
- **X-Omni** — 用离散语义图像词元统一视觉问答与合成；在图像词元上做强化学习，再用离线扩散解码器生成像素。
- **Lumina-mGPT 2.0** — Omni 版用统一图像词表完成稠密视觉预测、条件生成和编辑，作者另行发布文生图专版权重。
- **Tar** — 把语言模型的词表投影成视觉码本，使图文在理解和生成时使用对齐的离散表征，并允许按速度与画质选择解码器。
- **UniFork** — 图像理解和生成共享浅层 Transformer，在深层分成两支，以适应两类任务不同的对齐需求。
- **Pisces** — 在同一自回归模型中分开视觉编码路径，通过分阶段训练分别学习理解所需的语义和生成所需的细节。
- **FUDOKI** — 在双向上下文中用离散流匹配反复修订文字和图像 token，用于视觉理解与图像生成。
- **MMaDA** — 用同一离散扩散目标预测文字和图像 token，再通过混合思维链微调与 UniGRPO 训练推理和生成能力。
- **UniGen** — 模型先生成候选图像，再逐步核对每张图与提示词的对应关系，用自己的理解能力挑选结果。
- **DDT-LLaMA** — 自回归语言模型读写表示逐步扩散重建过程的词元，项目公开了视觉分词器和渲染器。
- **UniToken** — 把离散图像 token 和连续视觉特征送入同一自回归模型，在理解与生成中兼顾语义和细节。
- **VARGPT-v1.1** — 通过迭代指令微调和偏好优化，提升按指令生图能力并加入编辑任务。此处链接作者的编辑版权重。
- **ILLUME+** — 双重视觉分词同时保留语义与纹理，服务图像理解、生成和编辑，再由扩散解码器细化图像。
- **UGen** — 训练时逐步启用视觉词表，让同一个自回归 Transformer 学习生成文本、合成图像和回答视觉问题。
- **OmniMamba** — 用 Mamba-2 状态空间骨干预测文字和图像 token，并以分开的词表和任务专用低秩适配器支持理解与生成。
- **UniTok** — 通过多个码本扩大每个离散视觉词元的表示容量，作者同时发布了使用这些词元的理解与生成模型。
- **Janus-Pro** — 沿用 Janus 的双视觉编码器，分别服务于理解和图像 token 生成，并扩充训练数据。作者发布了 1B 和 7B 两种规模。
- **VARGPT** — 视觉问答采用下一词元预测，图像合成则在多尺度视觉词元上逐级预测下一尺度。
- **SynerGen-VL** — 通过视觉词元折叠降低高分辨率输入的开销，在下一词元预训练中渐进对齐视觉专家与语言模型。
- **ILLUME** — 在统一词元预测模型中加入自评任务，判断自己生成的图像是否与文字描述一致。
- **Liquid** — 将文本和离散图像编码置于共享词表，使因果语言模型可以联合学习视觉理解与图像生成。
- **MUSE-VL** — 训练视觉分词器时引入语义约束，使离散视觉编码更容易与语言词元对齐，服务图像理解和生成。
- **Janus** — 为理解与生成采用各自的视觉编码路径，随后由同一自回归 Transformer 处理。
- **UniMuMo** — 用共享码本表示音乐和人体动作，既能以文字描述输入，也能联合生成节奏对齐的音乐和动作。
- **Emu3** — 用下一词元预测建模文字、图像与视频。公开的 Stage1 能看图描述和生图，另有独立的 Chat 和 Gen 版本。
- **MIO** — 用同一套自回归词元处理文字、语音、图像和视频。公开版本的说明将视频理解列为强项，视频生成仍较弱。
- **VILA-U** — 用统一视觉编码器产生离散词元，自回归完成图像与视频的理解和生成。
- **Show-o** — 同一 Transformer 以自回归方式生成文字，以离散扩散生成或补全图像，也可输出交错图文。
- **Lumina-mGPT** — 渐进式微调支持多种图像分辨率。Omni 权重让同一个自回归模型兼顾视觉问答与条件图像生成。
- **Anole** — 微调 Chameleon 输出层中与图像有关的参数，使公开模型能在同一序列内交替生成文本与图像词元。
- **4M-21** — 将多模态掩码建模扩展到人体姿态、实例掩码、特征图与调色板，使这些表示都可参与可控生成。
- **Libra** — 路由视觉专家支持看图描述与问答；论文还展示了图像补全，并为文生图额外微调。此处链接基础模型。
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
- **SEED** — 将图像压缩为有因果顺序的离散语义词元，LoRA 微调后的语言模型既能描述图片也能生图。首版公开的是分词器。
- **RA-CM3** — 检索图文示例作为 CM3 的上下文，用于生成图像描述或合成图像。
- **Unified-IO** — 同一编码器–解码器读取图像和文字，输出描述、类别标签、深度图或生成图像。
- **DU-VLG** — 在图像描述和文生图两个方向联合训练序列模型，并用约束损失关联视觉输入与输出表征。
- **OFA** — 用同一个序列到序列模型预测词元，完成图像描述、视觉定位与文生图。
- **CM3** — 在含图文的网页上训练因果掩码模型，既能补全图文片段，也能零样本生成图像和描述。
- **ERNIE-ViLG** — 在中文图文对上双向训练自回归 Transformer，并联合优化图像序列预测与图像重建。
- **L-Verse** — 用增强视觉分词器和双向自回归 Transformer，让同一模型既能描述图像，也能根据描述生成图像。
- **UMT-BITG** — 将文字与视觉特征表示为序列，用一个 Transformer 训练图生文与文生图两个方向。
- **X-LXMERT** — 通过掩码预测离散视觉特征，同一多模态编码器可以生图、写描述和回答视觉问题。发布版本另附像素生成器。

</details>

<a id="family-hybrid"></a>

## 连续视觉表征与混合架构

文本预测和视觉生成怎样在不同目标或专家分支之间共享上下文？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [Fuxi: Conflict-Aware Tri-Level Coordination for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2612.09674) | arXiv 2026 | [代码](https://github.com/facebookresearch/fuxi) |
| [Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model](https://arxiv.org/abs/2612.03216) | arXiv 2026 | [代码](https://github.com/ernie-research/Beers) · [权重](https://huggingface.co/ernie-research/Beers-sft) |
| [WeGen2: Native Pixel-Space Modeling for Unified Multimodal Creation](https://arxiv.org/abs/2612.01618) | arXiv 2026 | [代码](https://github.com/WeChatCV/WeGen2) · [权重](https://huggingface.co/GrayShine/WeGen2) |
| [Let Vision-Language Models Generate Images through Their Representations](https://arxiv.org/abs/2611.31237) | arXiv 2026 | [代码](https://github.com/the-jb/integral) · [权重](https://huggingface.co/the-jb/Integral-9B) |
| [HiUni: Harmonizing Understanding and Generation in Shared Visual Space](https://arxiv.org/abs/2611.26107) | arXiv 2026 | [代码](https://github.com/ernie-research/HiUni) · [权重](https://huggingface.co/ernie-research/HiUni) |
| [UniSpark: Exploring Hybrid Attention for Multimodal Understanding and Generation](https://arxiv.org/abs/2611.16517) | arXiv 2026 | — |
| [WeLM-Image: A Unified Image Generation Model towards Visual Intelligence](https://arxiv.org/abs/2611.07392) | arXiv 2026 | — |
| [RynnUnify: Towards Unified Embodied Brain](https://arxiv.org/abs/2610.32965) | arXiv 2026 | [代码](https://github.com/alibaba-damo-academy/RynnUnify) · [权重](https://huggingface.co/Alibaba-DAMO-Academy/RynnUnify-Base) |
| [Scaling Unified Multimodal Models to Long-Horizon Interleaved Generation](https://arxiv.org/abs/2610.17080) | arXiv 2026 | — |
| [PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation](https://arxiv.org/abs/2609.38597) | arXiv 2026 | [代码](https://github.com/nv-tlabs/PixelUMM) · [权重](https://huggingface.co/nvidia/PixelUMM) |
| [SenseNova-U1.5: Towards Native Unified Visual Intelligence](https://arxiv.org/abs/2609.11929) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-U1) · [权重](https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT) |
| [Puffin-World: Scaling a Unified Multimodal Model with Native 3D World States](https://arxiv.org/abs/2609.04196) | arXiv 2026 | [代码](https://github.com/KangLiao929/Puffin/tree/main/Puffin-World) · [权重](https://huggingface.co/ACERobotics/Puffin-World) |
| [Object-Uni: A Unified Model for Object-Centric Spatial Understanding and Controllable Generation](https://arxiv.org/abs/2608.22757) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154103) | — |
| [MedUAG: Unified Understanding and Generation for Medical Multimodal Models](https://arxiv.org/abs/2608.18937) | arXiv 2026 | — |
| [UniSpace: Unified Visual Representation and Scalable Multimodal Modeling](https://arxiv.org/abs/2608.08676) | arXiv 2026 | [代码](https://github.com/yjb6/UniSpace) · [权重](https://huggingface.co/yjb6/UniSpace) |
| [Vision as Unified Multimodal Generation](https://arxiv.org/abs/2607.06560) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-Vision) · [权重](https://huggingface.co/sensenova/SenseNova-Vision-7B-MoT) |
| [Rosetta: Composable Native Multimodal Pretraining](https://arxiv.org/abs/2607.00293) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151897) | [代码](https://github.com/Lxiangyue/Rosetta) · [权重](https://huggingface.co/tencent/Rosetta-inference) |
| [Illuminating Unified Multimodal Model for Free-form Interleaved Text-Image Generation](https://arxiv.org/abs/2606.30054) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4757) | [代码](https://github.com/ChonghuinanWang/ILLUME-X) · [权重](https://huggingface.co/ChonghuinanWang/ILLUME-X) |
| [HYDRA-X: Native Unified Multimodal Models with Holistic Visual Tokenizers](https://arxiv.org/abs/2606.13289) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155676) | — |
| [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | arXiv 2026 | [代码](https://github.com/NVIDIA/cosmos-framework) · [权重](https://huggingface.co/nvidia/Cosmos3-Nano) |
| [Lance: Unified Multimodal Modeling by Multi-Task Synergy](https://arxiv.org/abs/2605.18678) | arXiv 2026 | [代码](https://github.com/bytedance/Lance) · [权重](https://huggingface.co/bytedance-research/Lance) |
| [SenseNova-U1: Unifying Multimodal Understanding and Generation with NEO-unify Architecture](https://arxiv.org/abs/2605.12500) | arXiv 2026 | [代码](https://github.com/OpenSenseNova/SenseNova-U1) · [权重](https://huggingface.co/sensenova/SenseNova-U1-8B-MoT) |
| [Mamoda2.5: Enhancing Unified Multimodal Model with DiT-MoE](https://arxiv.org/abs/2605.02641) | arXiv 2026 | [代码](https://github.com/bytedance/mammothmoda/tree/main/mamoda25) |
| [Tuna-2: Pixel Embeddings Beat Vision Encoders for Multimodal Understanding and Generation](https://arxiv.org/abs/2604.24763) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154633) | [代码](https://github.com/facebookresearch/tuna-2) |
| [Uni-ViGU: Towards Unified Video Generation and Understanding via A Diffusion-Based Video Generator](https://arxiv.org/abs/2604.08121) | arXiv 2026 | [代码](https://github.com/Fr0zenCrane/Uni-ViGU) · [权重](https://huggingface.co/Fr0zencr4nE/Uni-ViGU) |
| [Wan-Weaver: Interleaved Multi-modal Generation via Decoupled Training](https://arxiv.org/abs/2603.25706) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xing_Wan-Weaver_Interleaved_Multi-modal_Generation_via_Decoupled_Training_CVPR_2026_paper.html) | — |
| [HYDRA: Representation Harmonized Tokenization for Multimodal Generation and Understanding](https://arxiv.org/abs/2603.15228) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149164) | [代码](https://github.com/Tencent-Hunyuan/HYDRA) · [权重](https://huggingface.co/Xuerui123/HYdra) |
| [ChatUMM: Robust Context Tracking for Conversational Interleaved Generation](https://arxiv.org/abs/2602.06442) | [CVPR 2026 Workshop (GRAIL-V)](https://openaccess.thecvf.com/content/CVPR2026W/GRAIL-V/html/Dai_ChatUMM_Robust_Context_Tracking_for_Conversational_Interleaved_Generation_CVPRW_2026_paper.html) | — |
| [EMMA: Efficient Multimodal Understanding, Generation, and Editing with a Unified Architecture](https://arxiv.org/abs/2512.04810) | arXiv 2025 | — |
| [TUNA: Taming Unified Visual Representations for Native Unified Multimodal Models](https://arxiv.org/abs/2512.02014) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_TUNA_Taming_Unified_Visual_Representations_for_Native_Unified_Multimodal_Models_CVPR_2026_paper.html) | [代码](https://github.com/facebookresearch/tuna-2) |
| [HBridge: H-Shape Bridging of Heterogeneous Experts for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2511.20520) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_HBridge_H-Shape_Bridging_of_Heterogeneous_Experts_for_Unified_Multimodal_Understanding_CVPR_2026_paper.html) | — |
| [LightFusion: A Light-weighted, Double Fusion Framework for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2510.22946) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5009) | — |
| [Ming-UniVision: Joint Image Understanding and Generation with a Unified Continuous Tokenizer](https://arxiv.org/abs/2510.06590) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming-UniVision) · [权重](https://huggingface.co/inclusionAI/Ming-UniVision-16B-A3B) |
| [Skywork UniPic: Unified Autoregressive Modeling for Visual Understanding and Generation](https://arxiv.org/abs/2508.03320) | arXiv 2025 | [代码](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-1) · [权重](https://huggingface.co/Skywork/Skywork-UniPic-1.5B) |
| [Show-o2: Improved Native Unified Multimodal Models](https://arxiv.org/abs/2506.15564) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/43e8fd8b9581faa71a6a61602bc28435-Abstract-Conference.html) | [代码](https://github.com/showlab/Show-o) · [权重](https://huggingface.co/showlab/show-o2-7B-w-video-und) |
| [Emerging Properties in Unified Multimodal Pretraining](https://arxiv.org/abs/2505.14683) | arXiv 2025 | [代码](https://github.com/bytedance-seed/BAGEL) · [权重](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT) |
| [Mogao: An Omni Foundation Model for Interleaved Multi-Modal Generation](https://arxiv.org/abs/2505.05472) | arXiv 2025 | — |
| [Harmonizing Visual Representations for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2503.21979) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Harmonizing_Visual_Representations_for_Unified_Multimodal_Understanding_and_Generation_ICCV_2025_paper.html) | [代码](https://github.com/wusize/Harmon) · [权重](https://huggingface.co/wusize/Harmon-1_5B) |
| [Unified Autoregressive Visual Generation and Understanding with Continuous Tokens](https://arxiv.org/abs/2503.13436) | arXiv 2025 | — |
| [LMFusion: Adapting Pretrained Language Models for Multimodal Generation](https://arxiv.org/abs/2412.15188) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d33b1148c6ee6bb3ea9f056ae3301e6-Abstract-Conference.html) | — |
| [Orthus: Autoregressive Interleaved Image-Text Generation with Modality-Specific Heads](https://arxiv.org/abs/2412.00127) | [ICML 2025](https://proceedings.mlr.press/v267/kou25a.html) | [代码](https://github.com/SJTU-DENG-Lab/Orthus) · [权重](https://huggingface.co/SJTU-Deng-Lab/Orthus-7B-instruct) |
| [JetFormer: An Autoregressive Generative Model of Raw Images and Text](https://arxiv.org/abs/2411.19722) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d5a8e37f38a08c68162452dcba89ae9c-Abstract-Conference.html) | [代码](https://github.com/google-research/big_vision/tree/main/big_vision/configs/proj/jetformer) |
| [JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2411.07975) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_JanusFlow_Harmonizing_Autoregression_and_Rectified_Flow_for_Unified_Multimodal_Understanding_CVPR_2025_paper.html) | [代码](https://github.com/deepseek-ai/Janus) · [权重](https://huggingface.co/deepseek-ai/JanusFlow-1.3B) |
| [Mixture-of-Transformers: A Sparse and Scalable Architecture for Multi-Modal Foundation Models](https://arxiv.org/abs/2411.04996) | [TMLR 2025](https://openreview.net/forum?id=OutjGuJnNk) | [代码](https://github.com/facebookresearch/Mixture-of-Transformers) |
| [MMAR: Towards Lossless Multi-Modal Auto-Regressive Probabilistic Modeling](https://arxiv.org/abs/2410.10798) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_MMAR_Towards_Lossless_Multi-Modal_Auto-Regressive_Probabilistic_Modeling_CVPR_2025_paper.html) | — |
| [Transfusion: Predict the Next Token and Diffuse Images with One Multi-Modal Model](https://arxiv.org/abs/2408.11039) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/12678c3948153f4bc391f51e2082bd6e-Abstract-Conference.html) | — |
| [VL-GPT: A Generative Pre-trained Transformer for Vision and Language Understanding and Generation](https://arxiv.org/abs/2312.09251) | arXiv 2023 | — |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **Fuxi** — 同一个图文模型可输出文字回答、新图及编辑后的图像。不同任务的深度融合与专家池共用骨干；图像潜变量由联合训练的 VAE 解码，不调用独立生图模型。读视频与生成视频片段由另行训练的 Fuxi-Video 扩展验证。
- **Beers** — 同一权重可读取文字和图像，输出文本回答或直接生成、编辑 RGB 图像。各任务共享 Qwen3-VL 主干，使用内置像素预测头，不依赖独立生成器或 VAE。作者仓库提供训练代码，模型卡附推理代码。
- **WeGen2** — 非对称 MoT 的同一权重读取文字和参考图，直接生成或编辑 RGB 图像。理解与生成使用不同分支，不依赖外部生图模型或 VAE。公开权重的文字解码与视觉问答仍处于实验阶段，另有可选的提示词增强器。作者发布了推理代码。
- **Integral** — 融合冻结视觉编码器的多层特征，再在块与块的边界把现有视觉语言模型与生成分支连接起来。
- **HiUni** — 让理解与生成共享预训练视觉编码器和稠密主干，只在接近输出的位置加入像素扩散头与空间细节通路。
- **UniSpark** — 将全注意力与线性注意力结合，用于视觉问答、图像编辑和交错图文预测。
- **WeLM-Image** — 共享主干分别学习看图回答问题和流匹配图像生成；论文的基准结果主要覆盖生成与参考图编辑。
- **RynnUnify** — 交错生成语言推理与预测视频片段，用来规划动作并推演视觉结果。
- **Long-horizon interleaved generation** — 保留完整语义历史，按需检索早先的图像，使长篇交错生成中的人物和场景保持一致。
- **PixelUMM** — 线性投影图像块和时空视频块用于理解，并通过像素空间流匹配生成视觉内容。
- **SenseNova-U1.5** — 在以图像块为输入的模型中蒸馏文字渲染、编辑和合成专家，并保留视觉理解能力。
- **Puffin-World** — 联合建模外观、深度与重力，解析空间结构并生成后续相机视角及其对应几何。
- **Object-Uni** — 让朝向感知、姿态条件合成和新视角生成共享显式的物体实例姿态表征。
- **MedUAG** — 训练医学影像统一理解与生成模型，并在多种医学成像模态上评估图像解读和生成。
- **UniSpace** — 为冻结的语义视觉 Transformer 添加面向重建的图像块嵌入，使专家模型可用同一视觉空间回答问题、生成和编辑图像。
- **SenseNova-Vision** — 用文本、图像或混合输出来表示视觉任务，可直接生成分割和深度等稠密预测。
- **Rosetta** — 在共享专家外加入模态专属专家，引入图像生成能力时投影冲突梯度。
- **ILLUME-X** — 用变长图文序列训练模型，使它能在图文故事等任务中轮流写作和绘图。
- **HYDRA-X** — 图像和视频共用 Transformer 分词器，压缩时序特征，在共同的潜空间完成理解、生成与编辑。
- **Cosmos 3** — 通过混合 Transformer 联合处理和生成语言、图像、视频、音频及动作，用于具身任务。
- **Lance** — 以共享的多模态上下文从头训练两条专家分支，用于图像与视频的理解、生成和编辑。
- **SenseNova-U1** — 采用 NEO-unify 架构完成视觉理解、图像生成和图文交错回答。
- **Mamoda2.5** — 将自回归多模态理解与稀疏激活的扩散 Transformer 配对，用于视频生成与编辑。作者公开了视频推理代码。
- **Tuna-2** — 直接用图像块嵌入完成像素级理解与生成。作者提供推理代码，权重在发布说明中仍列为待开放。
- **Uni-ViGU** — 将视频的连续流匹配与文本的离散流匹配结合，为视频生成器加入理解能力。
- **Wan-Weaver** — 用代理文本训练规划器，用参考图像训练视觉生成分支，再结合两者输出连贯的图文序列。
- **HYDRA** — 让视觉特征经过生成与语义表征之间的瓶颈，使统一模型兼顾图像重建与理解所需的语义提取。
- **ChatUMM** — 在含干扰轮次的图文对话上训练，使模型在后续问答与编辑中仍能引用早先的图像。
- **EMMA** — 对视觉输入进行压缩，沿通道维度拼接理解和生成特征，用于视觉问答、图像生成与编辑。
- **Tuna** — 用同一连续图像与视频表征完成理解和生成。作者已公布推理代码，Tuna 权重在官方仓库仍列为待发布。
- **HBridge** — 在中间层连接异构语言与图像专家，两端保留模态专用层。
- **LightFusion** — 在预训练理解模型和生成模型的原有模块之间插入共享注意力，使两个分支能交换视觉信息。
- **Ming-UniVision** — MingTok 依次做底层视觉编码、语义扩展和图像重建；同一自回归骨干以连续视觉表征完成图像理解、生成和多轮编辑。
- **Skywork UniPic** — 1.5B 模型用 SigLIP2 做理解，用掩码自回归特征做合成，共享解码器完成生成与编辑。
- **Show-o2** — 文本头预测 token，流匹配头在共享的 3D VAE 空间生成图像或视频。链接指向进一步训练了视频理解的 7B 版本。
- **BAGEL** — 文字和图像专家共享注意力。交错预训练让模型既能回答图像问题，也能按指令编辑图像、预测下一帧。
- **Mogao** — 用双视觉编码器和交错位置编码衔接自回归文本生成与扩散图像生成，可续写图文交错序列。
- **Harmon** — 用掩码自回归图像编码器提供语义特征来回答问题，同时用这套视觉表征合成图像。
- **UniFluid** — 连续视觉词元与离散文本共用自回归模型，支持描述、问答、图像生成与编辑。
- **LMFusion** — 让冻结的文本模块与新训练的图像扩散模块共享注意力，使预训练语言模型可以读写交错图文。
- **Orthus** — 自回归骨干分别连接文本预测头和连续视觉特征扩散头，可做视觉问答，也可生成长篇交错图文。
- **JetFormer** — 联合训练归一化流和自回归 Transformer，同一个流模型在图像描述时作为编码器，在合成图像时作为解码器。
- **JanusFlow** — 在同一语言模型架构内，自回归生成文字，并用整流流生成图像。
- **MoT** — 不同模态使用独立前馈层、注意力参数和归一化参数，通过全序列注意力交换信息；论文分别验证离散预测和扩散式图像生成。
- **MMAR** — 骨干自回归读取连续图像块，每个预测图像块由小型扩散头建模，无需在每个去噪步重新运行骨干。
- **Transfusion** — 同一 Transformer 在混合序列中预测离散文本词元，并对连续图像块去噪。
- **VL-GPT** — 将连续图像嵌入与文本词元交错输入自回归 Transformer，用同一目标训练图像描述、视觉问答与生图。

</details>

<a id="family-diffusion"></a>

## 跨模态联合扩散与流模型

当图像和文字都由去噪或流模型生成时，怎样实现跨模态条件生成？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [CoRe: Jointly Learning Contextual Representations for Understanding and Generation](https://arxiv.org/abs/2611.31397) | arXiv 2026 | — |
| [Multimodal Flow: Unified Flow Modeling of Language and Vision in Embedding Spaces](https://arxiv.org/abs/2609.40362) | arXiv 2026 | [代码](https://github.com/hustvl/Multimodal-Flow) · [权重](https://huggingface.co/hustvl/Multimodal-Flow) |
| [UniModel: A Visual-Only Framework for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2511.16917) | arXiv 2025 | — |
| [Lumina-DiMOO: An Omni Diffusion Large Language Model for Multi-Modal Generation and Understanding](https://arxiv.org/abs/2510.06308) | arXiv 2025 | [代码](https://github.com/Alpha-VLLM/Lumina-DiMOO) · [权重](https://huggingface.co/Alpha-VLLM/Lumina-DiMOO) |
| [Lavida-O: Elastic Large Masked Diffusion Models for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2509.19244) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/52d7e1f59be8a140bd5c3b0b5b8bdee2-Abstract-Conference.html) | [代码](https://github.com/adobe-research/LaVida-O) · [权重](https://huggingface.co/jacklishufan/LaViDa-O-v1.0) |
| [Muddit: Liberating Generation Beyond Text-to-Image with a Unified Discrete Diffusion Model](https://arxiv.org/abs/2505.23606) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/73eebcdbc4e122eea5be2ca3823ffc26-Abstract-Conference.html) | [代码](https://github.com/M-E-AGI-Lab/Muddit) · [权重](https://huggingface.co/MeissonFlow/Muddit) |
| [OmniVDiff: Omni Controllable Video Diffusion for Generation and Understanding](https://arxiv.org/abs/2504.10825) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i13.38068) | [代码](https://github.com/Tele-AI/OmniVDiff) · [权重](https://modelscope.cn/models/XDoBetter/OmniVDiff) |
| [Unified Multimodal Discrete Diffusion](https://arxiv.org/abs/2503.20853) | arXiv 2025 | [代码](https://github.com/alexanderswerdlow/unidisc) · [权重](https://huggingface.co/aswerdlow/unidisc_interleaved) |
| [MMGen: Unified Multi-modal Image Generation and Understanding in One Go](https://arxiv.org/abs/2503.20644) | arXiv 2025 | [代码](https://github.com/jiepengwang/MMGen) · [权重](https://modelscope.cn/models/wangjiepeng/MMGen) |
| [Dual Diffusion for Unified Image Generation and Understanding](https://arxiv.org/abs/2501.00289) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_Dual_Diffusion_for_Unified_Image_Generation_and_Understanding_CVPR_2025_paper.html) | [代码](https://github.com/zijieli-Jlee/Dual-Diffusion) · [权重](https://huggingface.co/JleeOfficial/dual_diff_sd3_512_sft) |
| [OmniFlow: Any-to-Any Generation with Multi-Modal Rectified Flows](https://arxiv.org/abs/2412.01169) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_OmniFlow_Any-to-Any_Generation_with_Multi-Modal_Rectified_Flows_CVPR_2025_paper.html) | [代码](https://github.com/jacklishufan/OmniFlows) · [权重](https://huggingface.co/jacklishufan/OmniFlow-v0.5) |
| [Any-to-Any Generation via Composable Diffusion](https://arxiv.org/abs/2305.11846) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/33edf072fe44f19079d66713a1831550-Abstract-Conference.html) | [代码](https://github.com/microsoft/i-Code/tree/main/i-Code-V3) · [权重](https://huggingface.co/ZinengTang/CoDi) |
| [One Transformer Fits All Distributions in Multi-Modal Diffusion at Scale](https://arxiv.org/abs/2303.06555) | [ICML 2023](https://proceedings.mlr.press/v202/bao23a.html) | [代码](https://github.com/thu-ml/unidiffuser) · [权重](https://huggingface.co/thu-ml/unidiffuser-v1) |
| [Unified Discrete Diffusion for Simultaneous Vision-Language Generation](https://arxiv.org/abs/2211.14842) | [ICLR 2023](https://openreview.net/forum?id=8JqINxA-2a) | [代码](https://github.com/mhh0318/UniD3) · [权重](https://drive.google.com/file/d/1dVRp3lPrWS0EWFViYG3Bj_tHmD3riVZP/view) |
| [Versatile Diffusion: Text, Images and Variations All in One Diffusion Model](https://arxiv.org/abs/2211.08332) | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Xu_Versatile_Diffusion_Text_Images_and_Variations_All_in_One_Diffusion_ICCV_2023_paper.html) | [代码](https://github.com/SHI-Labs/Versatile-Diffusion) · [权重](https://huggingface.co/shi-labs/versatile-diffusion) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **CoRe** — 在用于理解的上下文表示空间中，通过连续流生成文本和图像。
- **Multimodal Flow** — 在文本与图像嵌入块上学习同一个连续流，用于视觉问答与图像生成。
- **UniModel** — 把文字也渲染成 RGB 像素，扩散模型既可将图像描述画成文字图，也可根据文字图生成场景。
- **Lumina-DiMOO** — 在完全离散的扩散模型中同时实现图像理解、文生图、图像编辑、补全和主体条件生成。
- **LaViDa-O** — 使用弹性混合 Transformer，让生图使用较轻分支，理解使用较深分支；可做视觉定位、编辑和问答。
- **Muddit** — 以预训练文生图模型接入轻量语言解码器，在理解和生成任务中并行预测离散图像与文本词元。
- **OmniVDiff** — 同一视频扩散网络从 RGB 视频预测结构图，也能用深度、分割等条件生成视频。理解任务在此指视频逐像素预测。
- **UniDisc** — 对文本和图像词元统一做离散扩散，支持描述图像、生成交错图文，以及同时补全文字和图像遮挡区域。
- **MMGen** — 同一个扩散模型可从 RGB 图像预测深度、法向和分割图，也能以这些视觉图为条件生成 RGB 图像。
- **Dual Diffusion** — 在同一损失下联合训练视觉和语言两条扩散分支，支持文生图、图像描述与视觉问答。
- **OmniFlow** — 对文字、图像和音频的联合分布做整流流建模，用于生成描述和跨模态合成。
- **CoDi** — 对齐各模态的扩散模型，既能为图像或声音生成描述，也能同步生成相互对应的音频和视频。
- **UniDiffuser** — 分别控制文字与图像潜变量的噪声水平，让同一个扩散 Transformer 可以看图写描述、文生图，也能联合生成图文对。
- **UniD3** — 借助统一离散扩散转移矩阵，同一模型可看图描述、按文作图或联合采样图文。
- **Versatile Diffusion** — 在图像描述、文生图和同模态变体生成之间共享扩散网络的部分层。

</details>

<a id="family-modular"></a>

## 语言模型与生成解码器

语言模型把什么表征传给专用解码器来还原图像或其他模态？

| 论文 | 发表渠道 | 复现资源 |
| :--- | :--- | :--- |
| [ThinkerBell: Understanding Before Generation for Track-Conditioned Video Motion Editing](https://arxiv.org/abs/2611.40295) | arXiv 2026 | — |
| [UMM-JEPA: Generative Pretraining via Masked Next-Scale Representation Prediction for Unified Multimodal Models](https://arxiv.org/abs/2611.18668) | arXiv 2026 | — |
| [S1-Omni-Image: A Unified Model for Scientific Image Understanding, Generation, and Editing](https://arxiv.org/abs/2606.24441) | arXiv 2026 | [代码](https://github.com/ScienceOne-AI/S1-Omni-Image) · [权重](https://huggingface.co/ScienceOne-AI/S1-Omni-Image) |
| [UniDDT: Unifying Multimodal Understanding and Generation with Decoupled Diffusion Transformer](https://arxiv.org/abs/2606.16255) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5824) | [代码](https://github.com/MCG-NJU/UniDDT) · [权重](https://huggingface.co/MCG-NJU/UniDDT) |
| [InternVL-U: Democratizing Unified Multimodal Models for Understanding, Reasoning, Generation and Editing](https://arxiv.org/abs/2603.09877) | arXiv 2026 | [代码](https://github.com/OpenGVLab/InternVL-U) · [权重](https://huggingface.co/InternVL-U/InternVL-U) |
| [Ming-Flash-Omni: A Sparse, Unified Architecture for Multimodal Perception and Generation](https://arxiv.org/abs/2510.24821) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming/tree/Ming-flash-omni-Preview) · [权重](https://huggingface.co/inclusionAI/Ming-flash-omni-Preview) |
| [Skywork UniPic 2.0: Building Kontext Model with Online RL for Unified Multimodal Model](https://arxiv.org/abs/2509.04548) | arXiv 2025 | [代码](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-2) · [权重](https://huggingface.co/Skywork/UniPic2-Metaquery-GRPO-9B) |
| [TBAC-UniImage: Unified Understanding and Generation by Ladder-Side Diffusion Tuning](https://arxiv.org/abs/2508.08098) | arXiv 2025 | [代码](https://github.com/Tencent-BAC/TBAC-UniImage) · [权重](https://huggingface.co/TencentBAC/TBAC-UniImage-3B) |
| [Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents](https://arxiv.org/abs/2508.05954) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/651516f9bc689d5508285f0784c0d90b-Abstract-Conference.html) | [代码](https://github.com/HL-hanlin/Bifrost-1) · [权重](https://huggingface.co/hanlincs/Bifrost-1) |
| [Qwen-Image Technical Report](https://arxiv.org/abs/2508.02324) | arXiv 2025 | [代码](https://github.com/QwenLM/Qwen-Image/tree/main/src/examples) · [权重](https://huggingface.co/Qwen/Qwen-Image-Edit) |
| [UniLiP: Adapting CLIP for Unified Multimodal Understanding, Generation and Editing](https://arxiv.org/abs/2507.23278) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/627e8695eca215f4268880f571193dc4-Abstract-Conference.html) | [代码](https://github.com/nnnth/UniLIP) · [权重](https://huggingface.co/kanashi6/UniLIP-3B) |
| [Omni-Video: Democratizing Unified Video Understanding and Generation](https://arxiv.org/abs/2507.06119) | arXiv 2025 | [代码](https://github.com/SAIS-FUXI/Omni-Video/tree/main/previous_version/Omni-Video1) · [权重](https://huggingface.co/howellyoung1/OmniVideo11B) |
| [Ovis-U1 Technical Report](https://arxiv.org/abs/2506.23044) | arXiv 2025 | [代码](https://github.com/AIDC-AI/Ovis-U1) · [权重](https://huggingface.co/ATH-MaaS/Ovis-U1-3B) |
| [OmniGen2: Towards Instruction-Aligned Multimodal Generation](https://arxiv.org/abs/2506.18871) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_OmniGen2_Towards_Instruction-Aligned_Multimodal_Generation_CVPR_2026_paper.html) | [代码](https://github.com/VectorSpaceLab/OmniGen2) · [权重](https://huggingface.co/OmniGen2/OmniGen2) |
| [UniWorld-V1: High-Resolution Semantic Encoders for Unified Visual Understanding and Generation](https://arxiv.org/abs/2506.03147) | arXiv 2025 | [代码](https://github.com/PKU-YuanGroup/UniWorld) · [权重](https://huggingface.co/LanguageBind/UniWorld-V1) |
| [OpenUni: A Simple Baseline for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.23661) | arXiv 2025 | [代码](https://github.com/wusize/OpenUni) · [权重](https://huggingface.co/wusize/openuni) |
| [MindOmni: Unleashing Reasoning Generation in Vision Language Models with RGPO](https://arxiv.org/abs/2505.13031) | arXiv 2025 | [代码](https://github.com/TencentARC/MindOmni) · [权重](https://huggingface.co/EasonXiao-888/MindOmni) |
| [BLIP3-o: A Family of Fully Open Unified Multimodal Models-Architecture, Training and Dataset](https://arxiv.org/abs/2505.09568) | arXiv 2025 | [代码](https://github.com/JiuhaiChen/BLIP3o) · [权重](https://huggingface.co/BLIP3o/BLIP3o-Model-8B) |
| [Ming-Lite-Uni: Advancements in Unified Architecture for Natural Multimodal Interaction](https://arxiv.org/abs/2505.02471) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming/tree/Ming-Lite-Omni-Preview/Ming-unify) · [权重](https://huggingface.co/inclusionAI/Ming-Lite-Uni) |
| [Nexus-Gen: Unified Image Understanding, Generation, and Editing via Prefilled Autoregression in Shared Embedding Space](https://arxiv.org/abs/2504.21356) | arXiv 2025 | [代码](https://github.com/modelscope/Nexus-Gen) · [权重](https://huggingface.co/modelscope/Nexus-GenV2) |
| [Transfer between Modalities with MetaQueries](https://arxiv.org/abs/2504.06256) | arXiv 2025 | [代码](https://github.com/facebookresearch/metaquery) |
| [MetaMorph: Multimodal Understanding and Generation via Instruction Tuning](https://arxiv.org/abs/2412.14164) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Tong_MetaMorph_Multimodal_Understanding_and_Generation_via_Instruction_Tuning_ICCV_2025_paper.html) | [代码](https://github.com/facebookresearch/metamorph) |
| [Spider: Any-to-Many Multimodal LLM](https://arxiv.org/abs/2411.09439) | arXiv 2024 | [代码](https://github.com/Layjins/Spider) |
| [PUMA: Empowering Unified MLLM with Multi-granular Visual Generation](https://arxiv.org/abs/2410.13861) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Fang_PUMA_Empowering_Unified_MLLM_with_Multi-granular_Visual_Generation_ICCV_2025_paper.html) | [代码](https://github.com/rongyaofang/PUMA) |
| [X-VILA: Cross-Modality Alignment for Large Language Model](https://arxiv.org/abs/2405.19335) | arXiv 2024 | — |
| [SEED-X: Multimodal Models with Unified Multi-granularity Comprehension and Generation](https://arxiv.org/abs/2404.14396) | arXiv 2024 | [代码](https://github.com/AILab-CVC/SEED-X) · [权重](https://huggingface.co/AILab-CVC/seed-x-17b-instruct) |
| [MM-Interleaved: Interleaved Image-Text Generative Modeling via Multi-modal Feature Synchronizer](https://arxiv.org/abs/2401.10208) | arXiv 2024 | [代码](https://github.com/OpenGVLab/MM-Interleaved) · [权重](https://huggingface.co/OpenGVLab/MM-Interleaved/tree/main/mm_interleaved_pretrain) |
| [MuMu-LLaMA: Multi-modal Music Understanding and Generation via Large Language Models](https://arxiv.org/abs/2412.06660) | [Expert Systems with Applications 2026](https://doi.org/10.1016/j.eswa.2025.130688) | [代码](https://github.com/shansongliu/MuMu-LLaMA) · [权重](https://huggingface.co/M2UGen/M2UGen-MusicGen-medium) |
| [Generative Multimodal Models are In-Context Learners](https://arxiv.org/abs/2312.13286) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Sun_Generative_Multimodal_Models_are_In-Context_Learners_CVPR_2024_paper.html) | [代码](https://github.com/baaivision/Emu/tree/main/Emu2) · [权重](https://huggingface.co/BAAI/Emu2) |
| [CoDi-2: In-Context, Interleaved, and Interactive Any-to-Any Generation](https://arxiv.org/abs/2311.18775) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Tang_CoDi-2_In-Context_Interleaved_and_Interactive_Any-to-Any_Generation_CVPR_2024_paper.html) | [代码](https://github.com/microsoft/i-Code/tree/main/CoDi-2) |
| [DreamLLM: Synergistic Multimodal Comprehension and Creation](https://arxiv.org/abs/2309.11499) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html) | [代码](https://github.com/RunpeiDong/DreamLLM) · [权重](https://huggingface.co/collections/RunpeiDong/dreamllm-65fa8297e12a435e55e4b5ca) |
| [NExT-GPT: Any-to-Any Multimodal LLM](https://arxiv.org/abs/2309.05519) | [ICML 2024](https://proceedings.mlr.press/v235/wu24e.html) | [代码](https://github.com/NExT-GPT/NExT-GPT) · [权重](https://huggingface.co/ChocoWu/nextgpt_7b_tiva_v0) |
| [Emu: Generative Pretraining in Multimodality](https://arxiv.org/abs/2307.05222) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/34d5143080c89a7ce10932c8c5e1907f-Abstract-Conference.html) | [代码](https://github.com/baaivision/Emu/tree/main/Emu1) · [权重](https://huggingface.co/BAAI/Emu) |
| [Generating Images with Multimodal Language Models](https://arxiv.org/abs/2305.17216) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/43a69d143273bd8215578bde887bb552-Abstract-Conference.html) | [代码](https://github.com/kohjingyu/gill) · [权重](https://github.com/kohjingyu/gill/tree/main/checkpoints/gill_opt) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **ThinkerBell** — 输入原视频、点轨迹和编辑指令；视觉–语言–轨迹推理器为独立的预训练视频扩散生成器提供条件，输出编辑后的视频。理解和生成不共用同一个主干。
- **UMM-JEPA** — 预训练阶段从粗到细预测连续感知表征，之后再接入像素渲染器完成图像生成。
- **S1-Omni-Image** — 科学视觉语言模型先理解任务，再用推理隐藏状态引导生成模块绘制科学图示或编辑图像。
- **UniDDT** — 用噪声视觉 Transformer 和语言模型共享视觉语义，再以独立的扩散解码器和语言解码器分别输出图像与文字。
- **InternVL-U** — 将承担理解的多模态语言模型与专用多模态扩散 Transformer 头结合，以生成和编辑图像。
- **Ming-Flash-Omni** — 稀疏专家骨干支持视听理解、图像编辑，以及语音、音效和音乐生成，权重链接指向 Preview 版。
- **Skywork UniPic 2.0** — MetaQuery 变体将视觉语言模型接到基于 SD3.5 的生成器。链接中的权重使用强化学习训练生成与编辑。
- **TBAC-UniImage** — 将多模态语言模型的多个中间层接入扩散模型，让图像生成利用不同层次的视觉表征。
- **Bifrost-1** — 在多模态语言模型中加入视觉生成分支，预测图像块级 CLIP 特征，再由适配后的扩散解码器还原图像。
- **Qwen-Image** — 论文用生成图像的方式表达分割和深度等稠密感知结果，图 5 展示了示例。链接指向图像编辑权重，基础文生图使用另一套权重。
- **UniLiP** — 为 CLIP 特征加入重建能力，将隐藏状态和可学习的查询一起用于扩散生成及编辑。
- **Omni-Video** — 多模态语言模型理解视频并预测连续视觉线索，再由扩散解码器据此生成或编辑视频。链接对应初代模型。
- **Ovis-U1** — 在 3B 模型中加入双向 token 细化模块和扩散解码器，联合训练视觉理解、文生图和编辑。
- **OmniGen2** — 分开的文本与图像解码路径保留语言模型的文字回答能力，同时支持指令编辑和参考图生成。
- **UniWorld** — 将冻结视觉语言模型和高分辨率语义编码器的特征送入流匹配生成器，支持图像操作、转换与合成。
- **OpenUni** — 通过可学习查询读取多模态语言模型，用轻量连接器为预训练扩散模型提供条件。作者按主干组合发布连接器权重。
- **MindOmni** — 在视觉语言模型中加入扩散解码器，强化学习阶段使用多模态反馈指导推理和图像生成。
- **BLIP3-o** — 先训练图像理解，再让扩散 Transformer 预测 CLIP 特征，最后将特征解码成图像。
- **Ming-Lite-Uni** — 用多尺度可学习查询连接冻结的多模态语言模型与可训练的扩散模型，支持图像生成和指令编辑。
- **Nexus-Gen** — 在共享空间内预填充并自回归预测视觉嵌入，再解码为生成或编辑后的图像。链接指向作者发布的 V2 权重。
- **MetaQueries** — 通过可学习查询读取冻结多模态语言模型的隐藏状态，为扩散解码器提供条件。发布资源包括训练代码和指令微调数据。
- **MetaMorph** — 指令微调同时预测词元和连续视觉特征，再由扩散解码器把视觉特征还原为图像。
- **Spider** — 经指令训练的语言模型输出模态信号，再由学习得到的控制器引导图像、音频和视频解码器，使同一条回答可以包含多种媒体。
- **PUMA** — 让多种粒度的视觉特征进出语言模型，用于视觉问答与图像编辑。作者已发布视觉解码器及权重，主干权重仍标为待发布。
- **X-VILA** — 将各模态编码器和扩散解码器与语言模型对齐，另设视觉嵌入通路，在跨模态对话生成图像或视频时传递输入的视觉细节。
- **SEED-X** — 适配不同宽高比的输入图像，用多粒度视觉表示兼顾语义生成与注重局部细节的编辑。
- **MM-Interleaved** — 在图文交错生成过程中，用特征同步模块把前面图像的细节传给文字和图像解码器。
- **MuMu-LLaMA / M²UGen** — 将音乐、图像、视频编码器接入语言模型，完成音乐问答、编辑与生成，链接指向 MusicGen 解码版本。 作者于 2023 年发表了早期的 M²UGen 报告。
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
| [Multimodal Duplex Interaction Agent](https://arxiv.org/abs/2609.08977) | arXiv 2026 | [代码](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) · [权重](https://huggingface.co/Gander-Omni/Gander) |
| [Raon-Speech Technical Report](https://arxiv.org/abs/2605.23912) | arXiv 2026 | [代码](https://github.com/krafton-ai/Raon-Speech) · [权重](https://huggingface.co/KRAFTON/Raon-SpeechChat-9B) |
| [MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction](https://arxiv.org/abs/2604.27393) | arXiv 2026 | [代码](https://github.com/OpenBMB/MiniCPM-o) · [权重](https://huggingface.co/openbmb/MiniCPM-o-4_5) |
| [HyperCLOVA X 8B Omni](https://arxiv.org/abs/2601.01792) | arXiv 2026 | [代码](https://github.com/NAVER-Cloud-HyperCLOVA-X/OmniServe) · [权重](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B) |
| [MiMo-Audio: Audio Language Models are Few-Shot Learners](https://arxiv.org/abs/2512.23808) | arXiv 2025 | [代码](https://github.com/XiaomiMiMo/MiMo-Audio) · [权重](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) |
| [Fun-Audio-Chat Technical Report](https://arxiv.org/abs/2512.20156) | arXiv 2025 | [代码](https://github.com/FunAudioLLM/Fun-Audio-Chat) · [权重](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) |
| [MOSS-Speech: Towards True Speech-to-Speech Models Without Text Guidance](https://arxiv.org/abs/2510.00499) | arXiv 2025 | [代码](https://github.com/OpenMOSS/MOSS-Speech) · [权重](https://huggingface.co/OpenMOSS-Team/MOSS-Speech) |
| [Qwen3-Omni Technical Report](https://arxiv.org/abs/2509.17765) | arXiv 2025 | [代码](https://github.com/QwenLM/Qwen3-Omni) · [权重](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| [Step-Audio 2 Technical Report](https://arxiv.org/abs/2507.16632) | arXiv 2025 | [代码](https://github.com/stepfun-ai/Step-Audio2) · [权重](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) |
| [Ming-Omni: A Unified Multimodal Model for Perception and Generation](https://arxiv.org/abs/2506.09344) | arXiv 2025 | [代码](https://github.com/inclusionAI/Ming/tree/v1.0) · [权重](https://huggingface.co/inclusionAI/Ming-Lite-Omni) |
| [VITA-Audio: Fast Interleaved Audio-Text Token Generation for Efficient Large Speech-Language Model](https://arxiv.org/abs/2505.03739) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8ae9cf363ea625161f885b798c1f1f78-Abstract-Conference.html) | [代码](https://github.com/VITA-MLLM/VITA-Audio) · [权重](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) |
| [LLaMA-Omni 2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis](https://arxiv.org/abs/2505.02625) | [ACL 2025](https://aclanthology.org/2025.acl-long.912/) | [代码](https://github.com/ictnlp/LLaMA-Omni2) · [权重](https://huggingface.co/ICTNLP/LLaMA-Omni2-3B) |
| [Kimi-Audio Technical Report](https://arxiv.org/abs/2504.18425) | arXiv 2025 | [代码](https://github.com/MoonshotAI/Kimi-Audio) · [权重](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) |
| [VocalNet: Speech LLMs with Multi-Token Prediction for Faster and High-Quality Generation](https://arxiv.org/abs/2504.04060) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.989/) | [代码](https://github.com/SJTU-OmniAgent/VocalNet) · [权重](https://huggingface.co/VocalNet/VocalNet-8B) |
| [Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215) | arXiv 2025 | [代码](https://github.com/QwenLM/Qwen2.5-Omni) · [权重](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) |
| [M2-omni: Advancing Omni-MLLM for Comprehensive Modality Support with Competitive Performance](https://arxiv.org/abs/2502.18778) | arXiv 2025 | — |
| [Step-Audio: Unified Understanding and Generation in Intelligent Speech Interaction](https://arxiv.org/abs/2502.11946) | arXiv 2025 | [代码](https://github.com/stepfun-ai/Step-Audio) · [权重](https://huggingface.co/stepfun-ai/Step-Audio-Chat) |
| [Baichuan-Omni-1.5 Technical Report](https://arxiv.org/abs/2501.15368) | arXiv 2025 | [代码](https://github.com/baichuan-inc/Baichuan-Omni-1.5) · [权重](https://huggingface.co/baichuan-inc/Baichuan-Omni-1d5) |
| [SALMONN-omni: A Standalone Speech LLM without Codec Injection for Full-duplex Conversation](https://arxiv.org/abs/2505.17060) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/233aee920dab065709145371b5900b8f-Abstract-Conference.html) | — |
| [VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction](https://arxiv.org/abs/2501.01957) | [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/6ce9d51dded7dac82b3b4d3dbb1d73bc-Abstract-Conference.html) | [代码](https://github.com/VITA-MLLM/VITA) · [权重](https://huggingface.co/VITA-MLLM/VITA-1.5) |
| [GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot](https://arxiv.org/abs/2412.02612) | arXiv 2024 | [代码](https://github.com/THUDM/GLM-4-Voice) · [权重](https://huggingface.co/THUDM/glm-4-voice-9b) |
| [Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM](https://arxiv.org/abs/2411.00774) | [ICML 2025](https://proceedings.mlr.press/v267/wang25aw.html) | [代码](https://github.com/VITA-MLLM/Freeze-Omni) · [权重](https://huggingface.co/VITA-MLLM/Freeze-Omni) |
| [OmniFlatten: An End-to-end GPT Model for Seamless Voice Conversation](https://arxiv.org/abs/2410.17799) | [ACL 2025](https://aclanthology.org/2025.acl-long.709/) | — |
| [Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities](https://arxiv.org/abs/2410.11190) | arXiv 2024 | [代码](https://github.com/gpt-omni/mini-omni2) · [权重](https://huggingface.co/gpt-omni/mini-omni2) |
| [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) | arXiv 2024 | [代码](https://github.com/kyutai-labs/moshi) · [权重](https://huggingface.co/collections/kyutai/moshi-v01-release-66eaeaf3302bef6bd9ad7acd) |
| [EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions](https://arxiv.org/abs/2409.18042) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_EMOVA_Empowering_Language_Models_to_See_Hear_and_Speak_with_CVPR_2025_paper.html) | [代码](https://github.com/emova-ollm/EMOVA) · [权重](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) |
| [LLaMA-Omni: Seamless Speech Interaction with Large Language Models](https://arxiv.org/abs/2409.06666) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/90d1fc07f46e31387978b88e7e057a31-Abstract-Conference.html) | [代码](https://github.com/ictnlp/LLaMA-Omni) · [权重](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) |
| [Mini-Omni: Language Models Can Hear, Talk While Thinking in Streaming](https://arxiv.org/abs/2408.16725) | arXiv 2024 | [代码](https://github.com/gpt-omni/mini-omni) · [权重](https://huggingface.co/gpt-omni/mini-omni) |
| [PSLM: Parallel Generation of Text and Speech with LLMs for Low-Latency Spoken Dialogue Systems](https://arxiv.org/abs/2406.12428) | [Findings of EMNLP 2024](https://aclanthology.org/2024.findings-emnlp.151/) | — |
| [Spirit LM: Interleaved Spoken and Written Language Model](https://arxiv.org/abs/2402.05755) | [TACL 2025](https://aclanthology.org/2025.tacl-1.2/) | [代码](https://github.com/facebookresearch/spiritlm) · [权重](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) |
| [Paralinguistics-Aware Speech-Empowered Large Language Models for Natural Conversation](https://arxiv.org/abs/2402.05706) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ecfa5340fd896e5314bc5e132b5dd5ca-Abstract-Conference.html) | [代码](https://github.com/naver-ai/usdm) · [权重](https://huggingface.co/naver-ai/USDM-DailyTalk) |
| [SpeechGPT: Empowering Large Language Models with Intrinsic Cross-Modal Conversational Abilities](https://arxiv.org/abs/2305.11000) | [Findings of EMNLP 2023](https://aclanthology.org/2023.findings-emnlp.1055/) | [代码](https://github.com/0nutation/SpeechGPT/tree/main/speechgpt) · [权重](https://huggingface.co/fnlp/SpeechGPT-7B-com) |

<details>
<summary>逐篇阅读笔记与发布说明</summary>

- **Gander** — 流式 Thinker–Talker 负责实时语音交互，异步推理组件处理耗时的工具任务。
- **Raon-Speech** — 面向韩语和英语语音问答与生成训练语言模型，链接中的 SpeechChat 版进一步学习双工对话中的轮次切换。
- **MiniCPM-o 4.5** — Omni-Flow 将摄像头输入、麦克风输入和语音输出放在同一时间线上，让模型能随场景变化调整回答。
- **HyperCLOVA X 8B Omni** — 可读取图像、视频、语音和文本，并用文本、图像或语音回答。权重于 2025 年 12 月公开。
- **MiMo-Audio** — 音频词元预训练支持音频理解和语音续写，指令微调版还能开展语音对话。
- **Fun-Audio-Chat** — 将语音词元分组送入 5 Hz 的语言骨干，再以 25 Hz 细化用于对话的语音输出。
- **MOSS-Speech** — 按模态划分模型层，直接从语音输入生成口头回答，无需文字中间结果。
- **Qwen3-Omni** — 混合专家 Thinker–Talker 可接收文字、图像、音频和视频，Instruct 权重支持多语言文字与语音回复。
- **Step-Audio 2** — 用连续音频输入和离散语音输出支持依赖语调的对话；链接指向公开的 mini 版本。
- **Ming-Omni** — 用模态专用路由接入共享语言模型，分别通过语音和图像解码器生成内容。链接中的 Lite 版可读入视频，输出文字、图像或语音。
- **VITA-Audio** — 在交错生成文本与语音序列时，一次前向预测多个音频词元以降低语音对话延迟。
- **LLaMA-Omni 2** — 在 Qwen2.5 上接入自回归流式语音解码器，完成语音问答与指令跟随。
- **Kimi-Audio** — 用连续音频特征做理解，用离散词元和流式流匹配解码器生成口头回答。
- **VocalNet** — 语音语言模型每步同时预测多个语音单元，加速口头对话中的生成。
- **Qwen2.5-Omni** — Thinker 读取文本、图像、音频和视频，Talker 利用隐藏状态流式生成语音，同时保留文字回答。
- **M2-omni** — 读入文字、图像、视频和音频，直接预测语音词元；生成图像时则先写出描述，再交给外接的 Stable Diffusion 模型。
- **Step-Audio** — 130B 对话模型能理解语音请求，并调节回答中的情绪、方言等表达方式。
- **Baichuan-Omni-1.5** — 对齐视觉、音频与文字，通过保留声学及语义信息的音频分词器直接生成语音回答。
- **SALMONN-omni** — 单个语音语言模型学习何时倾听、何时说话，语言模型的词表无需加入音频编解码词元。 该模型的首份报告于 2024 年 11 月公开。
- **VITA-1.5** — 读取图像、视频和语音，通过模型内部的输出模块流式生成口头回答。 该版本于 2024 年 12 月公开。
- **GLM-4-Voice** — 交错训练语音与文本，可用中文或英文回答，并按要求调整语速、方言或语气。
- **Freeze-Omni** — 冻结文本骨干，训练语音输入和输出模块，实现低延迟、可打断的对话。
- **OmniFlatten** — 把文字与语音流展开成一个序列，用同一个 GPT 骨干逐步学习轮流对话和双工交谈。
- **Mini-Omni2** — 对齐视觉与音频编码器，让模型用语音回答图像或口头问题，并可按口令打断。
- **Moshi** — 用并行音频流分别表示用户和系统，实现可同时听和说的全双工语音对话。
- **EMOVA** — 结合视觉问答与语音对话，分开建模语义和声学单元以控制生成语音的情绪。
- **LLaMA-Omni** — 接入语音编码器和流式解码器，让 Llama 直接听取指令，并同时给出文字和语音回答。
- **Mini-Omni** — 让语言模型听取问题，同时组织文字回答并流式生成语音。
- **PSLM** — 并行输出文字与语音单元，在语音问答中缩短等待回答的时间。
- **Spirit LM** — 在词边界处交错排列语音和文字词元，增强版还使用表示音高与风格的词元。
- **USDM** — 学习保留韵律的语音与文本表征，再用对话数据微调以生成口头回答。
- **SpeechGPT** — 把离散语音单元引入语言模型，再做跨模态指令微调，使其能听取口头提示并用语音作答。

</details>
