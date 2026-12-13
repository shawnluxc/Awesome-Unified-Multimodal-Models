# Author code and model weights · 作者代码与权重

[English](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [Releases / 模型](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/releases) · [Benchmarks / 评测](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/benchmarks)

Links point to an author implementation or released model, which can require an access request. A dash means a matching link has yet to be verified. 权重可能需要申请。某些公开版本仅实现论文的部分能力，详见逐篇说明。

[Discrete visual tokens · 离散视觉词元](#resources-token) · [Continuous vision and hybrid backbones · 连续视觉表征与混合架构](#resources-hybrid) · [Joint diffusion and flow across modalities · 跨模态联合扩散与流模型](#resources-diffusion) · [Language models with generation decoders · 语言模型与生成解码器](#resources-modular) · [Speech and real-time multimodal dialogue · 语音与实时多模态对话](#resources-speech)

<a id="resources-token"></a>

## Discrete visual tokens · 离散视觉词元

| Model | Venue | Code | Weights |
| :--- | :--- | :--- | :--- |
| [Intern Lumina U2](https://arxiv.org/abs/2610.20818) | arXiv 2026 | [Code](https://github.com/InternLM/InternLumina-U2) | [Weights](https://huggingface.co/internlm/InternLumina-U2) |
| [UniAR](https://arxiv.org/abs/2606.18249) | [ICML 2026](https://proceedings.mlr.press/v306/peng26k.html) | [Code](https://github.com/ShareLab-SII/UniAR) | [Weights](https://huggingface.co/ShareLab-SII/UniAR-RL) |
| [LLaDA2.0-Uni](https://arxiv.org/abs/2604.20796) | arXiv 2026 | [Code](https://github.com/inclusionAI/LLaDA2.0-Uni) | [Weights](https://huggingface.co/inclusionAI/LLaDA2.0-Uni) |
| [Dynin-Omni](https://arxiv.org/abs/2604.00007) | arXiv 2026 | [Code](https://github.com/AIDASLab/Dynin-Omni) | [Weights](https://huggingface.co/snu-aidas/Dynin-Omni) |
| [LongCat-Next](https://arxiv.org/abs/2603.27538) | arXiv 2026 | [Code](https://github.com/meituan-longcat/LongCat-Next) | [Weights](https://huggingface.co/meituan-longcat/LongCat-Next) |
| [Omni-Diffusion](https://arxiv.org/abs/2603.06577) | [ICML 2026](https://proceedings.mlr.press/v306/li26dv.html) | [Code](https://github.com/VITA-MLLM/Omni-Diffusion) | [Weights](https://huggingface.co/lijiang/Omni-Diffusion) |
| [Kelix](https://arxiv.org/abs/2602.09843) | arXiv 2026 | [Code](https://github.com/Kuaishou-OneRec/Kelix) | [Weights](https://huggingface.co/OpenOneRec/Kelix-SFT) |
| [Emu3.5](https://arxiv.org/abs/2510.26583) | arXiv 2025 | [Code](https://github.com/baaivision/Emu3.5) | [Weights](https://huggingface.co/BAAI/Emu3.5) |
| [Uni-X](https://arxiv.org/abs/2509.24365) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c8c7ae251c1d2241d0f1186ea90bf7c9-Abstract-Conference.html) | [Code](https://github.com/CURRENTF/Uni-X) | [Weights](https://huggingface.co/JitaiHao/Uni-X-3B) |
| [OneCAT](https://arxiv.org/abs/2509.03498) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_OneCAT_Decoder-Only_Auto-Regressive_Model_for_Unified_Understanding_and_Generation_CVPR_2026_paper.html) | [Code](https://github.com/onecat-ai/OneCAT) | [Weights](https://huggingface.co/onecat-ai/OneCAT-3B) |
| [X-Omni](https://arxiv.org/abs/2507.22058) | arXiv 2025 | [Code](https://github.com/X-Omni-Team/X-Omni) | [Weights](https://huggingface.co/X-Omni/X-Omni-SFT) |
| [Lumina-mGPT 2.0](https://arxiv.org/abs/2507.17801) | arXiv 2025 | [Code](https://github.com/Alpha-VLLM/Lumina-mGPT-2.0) | [Weights](https://huggingface.co/Alpha-VLLM/Lumina-mGPT-2.0-Omni) |
| [Tar](https://arxiv.org/abs/2506.18898) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e87b1e06be8c3594c810e8991e77ea40-Abstract-Conference.html) | [Code](https://github.com/csuhan/Tar) | [Weights](https://huggingface.co/ByteDance-Seed/Tar-7B) |
| [UniFork](https://arxiv.org/abs/2506.17202) | arXiv 2025 | [Code](https://github.com/tliby/UniFork) | — |
| [FUDOKI](https://arxiv.org/abs/2505.20147) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/74e9002aef14078b3a6346129990763f-Abstract-Conference.html) | [Code](https://github.com/fudoki-hku/FUDOKI) | [Weights](https://huggingface.co/LucasJinWang/FUDOKI) |
| [MMaDA](https://arxiv.org/abs/2505.15809) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/caa934a507a952698d54efb24845fc4b-Abstract-Conference.html) | [Code](https://github.com/Gen-Verse/MMaDA) | [Weights](https://huggingface.co/Gen-Verse/MMaDA-8B-MixCoT) |
| [UniGen](https://arxiv.org/abs/2505.14682) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/df871dd955ccec229d6d269a2248b4ed-Abstract-Conference.html) | [Code](https://github.com/apple-aiml-research/ml-unigen) | — |
| [DDT-LLaMA](https://arxiv.org/abs/2504.14666) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Pan_Generative_Multimodal_Pretraining_with_Discrete_Diffusion_Timestep_Tokens_CVPR_2025_paper.html) | [Code](https://github.com/selftok-team/SelftokTokenizer) | — |
| [UniToken](https://arxiv.org/abs/2504.04423) | [CVPR 2025 Workshop (MMFM)](https://openaccess.thecvf.com/content/CVPR2025W/MMFM/html/Jiao_UniToken_Harmonizing_Multimodal_Understanding_and_Generation_through_Unified_Visual_Encoding_CVPRW_2025_paper.html) | [Code](https://github.com/SxJyJay/UniToken) | [Weights](https://huggingface.co/OceanJay/UniToken-AnyRes-StageII) |
| [VARGPT-v1.1](https://arxiv.org/abs/2504.02949) | arXiv 2025 | [Code](https://github.com/VARGPT-family/VARGPT-v1.1) | [Weights](https://huggingface.co/VARGPT-family/VARGPT-v1.1-edit) |
| [ILLUME+](https://arxiv.org/abs/2504.01934) | [CVPR 2026 (author-reported)](https://github.com/illume-unified-mllm/ILLUME_plus) | [Code](https://github.com/illume-unified-mllm/ILLUME_plus) | [Weights](https://huggingface.co/ILLUME-MLLM/illume_plus-qwen2_5-7b-hf) |
| [OmniMamba](https://arxiv.org/abs/2503.08686) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4317) | [Code](https://github.com/hustvl/OmniMamba) | [Weights](https://huggingface.co/hustvl/OmniMamba) |
| [UniTok](https://arxiv.org/abs/2502.20321) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bbe04d329d531e8814f1199098bd8fb6-Abstract-Conference.html) | [Code](https://github.com/FoundationVision/UniTok) | [Weights](https://huggingface.co/FoundationVision/unitok_mllm) |
| [Janus-Pro](https://arxiv.org/abs/2501.17811) | arXiv 2025 | [Code](https://github.com/deepseek-ai/Janus) | [Weights](https://huggingface.co/deepseek-ai/Janus-Pro-7B) |
| [VARGPT](https://arxiv.org/abs/2501.12327) | arXiv 2025 | [Code](https://github.com/VARGPT-family/VARGPT) | [Weights](https://huggingface.co/VARGPT-family/VARGPT_LLaVA-v1) |
| [Liquid](https://arxiv.org/abs/2412.04332) | [IJCV 2026](https://doi.org/10.1007/s11263-025-02639-5) | [Code](https://github.com/FoundationVision/Liquid) | [Weights](https://huggingface.co/Junfeng5/Liquid_V1_7B) |
| [Janus](https://arxiv.org/abs/2410.13848) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Janus_Decoupling_Visual_Encoding_for_Unified_Multimodal_Understanding_and_Generation_CVPR_2025_paper.html) | [Code](https://github.com/deepseek-ai/Janus) | [Weights](https://huggingface.co/deepseek-ai/Janus-1.3B) |
| [UniMuMo](https://arxiv.org/abs/2410.04534) | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/34752) | [Code](https://github.com/hanyangclarence/UniMuMo) | [Weights](https://huggingface.co/ClarenceY/unimumo) |
| [Emu3](https://arxiv.org/abs/2409.18869) | [Nature 2026](https://www.nature.com/articles/s41586-025-10041-x) | [Code](https://github.com/baaivision/Emu3) | [Weights](https://huggingface.co/collections/BAAI/emu3-66f4e64f70850ff358a2e60f) |
| [MIO](https://arxiv.org/abs/2409.17692) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.255/) | [Code](https://github.com/MIO-Team/MIO) | [Weights](https://huggingface.co/m-a-p/MIO-7B-Instruct) |
| [VILA-U](https://arxiv.org/abs/2409.04429) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e9e140df6de01afb672cb859d203c307-Abstract-Conference.html) | [Code](https://github.com/mit-han-lab/vila-u) | [Weights](https://huggingface.co/mit-han-lab/vila-u-7b-256) |
| [Show-o](https://arxiv.org/abs/2408.12528) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45f0d179ef7e10eb7366550cd4e574ae-Abstract-Conference.html) | [Code](https://github.com/showlab/Show-o) | [Weights](https://huggingface.co/showlab/show-o-512x512) |
| [Lumina-mGPT](https://arxiv.org/abs/2408.02657) | [IJCV 2026](https://doi.org/10.1007/s11263-026-02795-2) | [Code](https://github.com/Alpha-VLLM/Lumina-mGPT) | [Weights](https://huggingface.co/Alpha-VLLM/Lumina-mGPT-7B-768-Omni) |
| [Anole](https://arxiv.org/abs/2407.06135) | arXiv 2024 | [Code](https://github.com/GAIR-NLP/anole) | [Weights](https://huggingface.co/GAIR/Anole-7b-v0.1) |
| [4M-21](https://arxiv.org/abs/2406.09406) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/71883294314045d60c900113a359934b-Abstract-Conference.html) | [Code](https://github.com/apple/ml-4m) | [Weights](https://huggingface.co/EPFL-VILAB/4M-21_L) |
| [Libra](https://arxiv.org/abs/2405.10140) | [ICML 2024](https://proceedings.mlr.press/v235/xu24ab.html) | [Code](https://github.com/YifanXu74/Libra) | [Weights](https://huggingface.co/YifanXu/libra-11b-base) |
| [Chameleon](https://arxiv.org/abs/2405.09818) | arXiv 2024 | [Code](https://github.com/facebookresearch/chameleon) | [Weights](https://huggingface.co/facebook/chameleon-7b) |
| [AnyGPT](https://arxiv.org/abs/2402.12226) | [ACL 2024](https://aclanthology.org/2024.acl-long.521/) | [Code](https://github.com/OpenMOSS/AnyGPT) | [Weights](https://huggingface.co/fnlp/AnyGPT-chat) |
| [LWM](https://arxiv.org/abs/2402.08268) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/71859ac75d53879d9bbd2f4b77b59929-Abstract-Conference.html) | [Code](https://github.com/LargeWorldModel/LWM) | [Weights](https://huggingface.co/LargeWorldModel/LWM-1M-Jax) |
| [Video-LaVIT](https://arxiv.org/abs/2402.03161) | [ICML 2024](https://proceedings.mlr.press/v235/jin24f.html) | [Code](https://github.com/jy0205/LaVIT/tree/main/VideoLaVIT) | [Weights](https://huggingface.co/rain1011/Video-LaVIT-v1) |
| [Unified-IO 2](https://arxiv.org/abs/2312.17172) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Lu_Unified-IO_2_Scaling_Autoregressive_Multimodal_Models_with_Vision_Language_Audio_CVPR_2024_paper.html) | [Code](https://github.com/allenai/unified-io-2) | [Weights](https://github.com/allenai/unified-io-2#checkpoints) |
| [4M](https://arxiv.org/abs/2312.06647) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/b6446566965fa38e183650728ab70318-Abstract-Conference.html) | [Code](https://github.com/apple/ml-4m) | [Weights](https://huggingface.co/EPFL-VILAB/4M-7_B_CC12M) |
| [SEED-LLaMA](https://arxiv.org/abs/2310.01218) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/97011c648eda678424f9292dadeae72e-Abstract-Conference.html) | [Code](https://github.com/AILab-CVC/SEED) | [Weights](https://huggingface.co/AILab-CVC/seed-llama-8b-sft) |
| [LaVIT](https://arxiv.org/abs/2309.04669) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/e1762b64958760f7bfabe3a7062d007f-Abstract-Conference.html) | [Code](https://github.com/jy0205/LaVIT/tree/main/LaVIT) | [Weights](https://huggingface.co/rain1011/LaVIT-7B-v2) |
| [UnIVAL](https://arxiv.org/abs/2307.16184) | [TMLR 2023](https://openreview.net/forum?id=4uflhObpcp) | [Code](https://github.com/mshukor/UnIVAL) | [Weights](https://data.isir.upmc.fr/unival/models/unival_s2_hs/) |
| [SEED](https://arxiv.org/abs/2307.08041) | arXiv 2023 | [Code](https://github.com/AILab-CVC/SEED/tree/v1) | — |
| [Unified-IO](https://arxiv.org/abs/2206.08916) | [ICLR 2023](https://openreview.net/forum?id=E01k9048soZ) | [Code](https://github.com/allenai/unified-io-inference) | [Weights](https://github.com/allenai/unified-io-inference#model-weights) |
| [OFA](https://arxiv.org/abs/2202.03052) | [ICML 2022](https://proceedings.mlr.press/v162/wang22al.html) | [Code](https://github.com/OFA-Sys/OFA) | [Weights](https://huggingface.co/OFA-Sys/ofa-base) |
| [UMT-BITG](https://arxiv.org/abs/2110.09753) | [ACM MM 2021 (Industrial Track)](https://2021.acmmm.org/documents/ACMMM21_Full_Technical_Program_18_4.pdf#page=31) | [Code](https://github.com/researchmm/generate-it) | [Weights](https://huggingface.co/datasets/HYPJUDY/generate-it/tree/main/models/ours) |
| [X-LXMERT](https://arxiv.org/abs/2009.11278) | [EMNLP 2020](https://aclanthology.org/2020.emnlp-main.707/) | [Code](https://github.com/allenai/x-lxmert) | [Weights](https://github.com/allenai/x-lxmert#pretraining) |

<a id="resources-hybrid"></a>

## Continuous vision and hybrid backbones · 连续视觉表征与混合架构

| Model | Venue | Code | Weights |
| :--- | :--- | :--- | :--- |
| [Fuxi](https://arxiv.org/abs/2612.09674) | arXiv 2026 | [Code](https://github.com/facebookresearch/fuxi) | — |
| [Beers](https://arxiv.org/abs/2612.03216) | arXiv 2026 | [Code](https://github.com/ernie-research/Beers) | [Weights](https://huggingface.co/ernie-research/Beers-sft) |
| [WeGen2](https://arxiv.org/abs/2612.01618) | arXiv 2026 | [Code](https://github.com/WeChatCV/WeGen2) | [Weights](https://huggingface.co/GrayShine/WeGen2) |
| [Integral](https://arxiv.org/abs/2611.31237) | arXiv 2026 | [Code](https://github.com/the-jb/integral) | [Weights](https://huggingface.co/the-jb/Integral-9B) |
| [HiUni](https://arxiv.org/abs/2611.26107) | arXiv 2026 | [Code](https://github.com/ernie-research/HiUni) | [Weights](https://huggingface.co/ernie-research/HiUni) |
| [RynnUnify](https://arxiv.org/abs/2610.32965) | arXiv 2026 | [Code](https://github.com/alibaba-damo-academy/RynnUnify) | [Weights](https://huggingface.co/Alibaba-DAMO-Academy/RynnUnify-Base) |
| [PixelUMM](https://arxiv.org/abs/2609.38597) | arXiv 2026 | [Code](https://github.com/nv-tlabs/PixelUMM) | [Weights](https://huggingface.co/nvidia/PixelUMM) |
| [SenseNova-U1.5](https://arxiv.org/abs/2609.11929) | arXiv 2026 | [Code](https://github.com/OpenSenseNova/SenseNova-U1) | [Weights](https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT) |
| [Puffin-World](https://arxiv.org/abs/2609.04196) | arXiv 2026 | [Code](https://github.com/KangLiao929/Puffin/tree/main/Puffin-World) | [Weights](https://huggingface.co/ACERobotics/Puffin-World) |
| [UniSpace](https://arxiv.org/abs/2608.08676) | arXiv 2026 | [Code](https://github.com/yjb6/UniSpace) | [Weights](https://huggingface.co/yjb6/UniSpace) |
| [SenseNova-Vision](https://arxiv.org/abs/2607.06560) | arXiv 2026 | [Code](https://github.com/OpenSenseNova/SenseNova-Vision) | [Weights](https://huggingface.co/sensenova/SenseNova-Vision-7B-MoT) |
| [Rosetta](https://arxiv.org/abs/2607.00293) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151897) | [Code](https://github.com/Lxiangyue/Rosetta) | [Weights](https://huggingface.co/tencent/Rosetta-inference) |
| [ILLUME-X](https://arxiv.org/abs/2606.30054) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4757) | [Code](https://github.com/ChonghuinanWang/ILLUME-X) | [Weights](https://huggingface.co/ChonghuinanWang/ILLUME-X) |
| [Cosmos 3](https://arxiv.org/abs/2606.02800) | arXiv 2026 | [Code](https://github.com/NVIDIA/cosmos-framework) | [Weights](https://huggingface.co/nvidia/Cosmos3-Nano) |
| [Lance](https://arxiv.org/abs/2605.18678) | arXiv 2026 | [Code](https://github.com/bytedance/Lance) | [Weights](https://huggingface.co/bytedance-research/Lance) |
| [SenseNova-U1](https://arxiv.org/abs/2605.12500) | arXiv 2026 | [Code](https://github.com/OpenSenseNova/SenseNova-U1) | [Weights](https://huggingface.co/sensenova/SenseNova-U1-8B-MoT) |
| [Mamoda2.5](https://arxiv.org/abs/2605.02641) | arXiv 2026 | [Code](https://github.com/bytedance/mammothmoda/tree/main/mamoda25) | — |
| [Tuna-2](https://arxiv.org/abs/2604.24763) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154633) | [Code](https://github.com/facebookresearch/tuna-2) | — |
| [Uni-ViGU](https://arxiv.org/abs/2604.08121) | arXiv 2026 | [Code](https://github.com/Fr0zenCrane/Uni-ViGU) | [Weights](https://huggingface.co/Fr0zencr4nE/Uni-ViGU) |
| [HYDRA](https://arxiv.org/abs/2603.15228) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149164) | [Code](https://github.com/Tencent-Hunyuan/HYDRA) | [Weights](https://huggingface.co/Xuerui123/HYdra) |
| [Tuna](https://arxiv.org/abs/2512.02014) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_TUNA_Taming_Unified_Visual_Representations_for_Native_Unified_Multimodal_Models_CVPR_2026_paper.html) | [Code](https://github.com/facebookresearch/tuna-2) | — |
| [Ming-UniVision](https://arxiv.org/abs/2510.06590) | arXiv 2025 | [Code](https://github.com/inclusionAI/Ming-UniVision) | [Weights](https://huggingface.co/inclusionAI/Ming-UniVision-16B-A3B) |
| [Skywork UniPic](https://arxiv.org/abs/2508.03320) | arXiv 2025 | [Code](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-1) | [Weights](https://huggingface.co/Skywork/Skywork-UniPic-1.5B) |
| [Show-o2](https://arxiv.org/abs/2506.15564) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/43e8fd8b9581faa71a6a61602bc28435-Abstract-Conference.html) | [Code](https://github.com/showlab/Show-o) | [Weights](https://huggingface.co/showlab/show-o2-7B-w-video-und) |
| [BAGEL](https://arxiv.org/abs/2505.14683) | arXiv 2025 | [Code](https://github.com/bytedance-seed/BAGEL) | [Weights](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT) |
| [Harmon](https://arxiv.org/abs/2503.21979) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Harmonizing_Visual_Representations_for_Unified_Multimodal_Understanding_and_Generation_ICCV_2025_paper.html) | [Code](https://github.com/wusize/Harmon) | [Weights](https://huggingface.co/wusize/Harmon-1_5B) |
| [Orthus](https://arxiv.org/abs/2412.00127) | [ICML 2025](https://proceedings.mlr.press/v267/kou25a.html) | [Code](https://github.com/SJTU-DENG-Lab/Orthus) | [Weights](https://huggingface.co/SJTU-Deng-Lab/Orthus-7B-instruct) |
| [JetFormer](https://arxiv.org/abs/2411.19722) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d5a8e37f38a08c68162452dcba89ae9c-Abstract-Conference.html) | [Code](https://github.com/google-research/big_vision/tree/main/big_vision/configs/proj/jetformer) | — |
| [JanusFlow](https://arxiv.org/abs/2411.07975) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_JanusFlow_Harmonizing_Autoregression_and_Rectified_Flow_for_Unified_Multimodal_Understanding_CVPR_2025_paper.html) | [Code](https://github.com/deepseek-ai/Janus) | [Weights](https://huggingface.co/deepseek-ai/JanusFlow-1.3B) |
| [MoT](https://arxiv.org/abs/2411.04996) | [TMLR 2025](https://openreview.net/forum?id=OutjGuJnNk) | [Code](https://github.com/facebookresearch/Mixture-of-Transformers) | — |

<a id="resources-diffusion"></a>

## Joint diffusion and flow across modalities · 跨模态联合扩散与流模型

| Model | Venue | Code | Weights |
| :--- | :--- | :--- | :--- |
| [Multimodal Flow](https://arxiv.org/abs/2609.40362) | arXiv 2026 | [Code](https://github.com/hustvl/Multimodal-Flow) | [Weights](https://huggingface.co/hustvl/Multimodal-Flow) |
| [Lumina-DiMOO](https://arxiv.org/abs/2510.06308) | arXiv 2025 | [Code](https://github.com/Alpha-VLLM/Lumina-DiMOO) | [Weights](https://huggingface.co/Alpha-VLLM/Lumina-DiMOO) |
| [LaViDa-O](https://arxiv.org/abs/2509.19244) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/52d7e1f59be8a140bd5c3b0b5b8bdee2-Abstract-Conference.html) | [Code](https://github.com/adobe-research/LaVida-O) | [Weights](https://huggingface.co/jacklishufan/LaViDa-O-v1.0) |
| [Muddit](https://arxiv.org/abs/2505.23606) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/73eebcdbc4e122eea5be2ca3823ffc26-Abstract-Conference.html) | [Code](https://github.com/M-E-AGI-Lab/Muddit) | [Weights](https://huggingface.co/MeissonFlow/Muddit) |
| [OmniVDiff](https://arxiv.org/abs/2504.10825) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i13.38068) | [Code](https://github.com/Tele-AI/OmniVDiff) | [Weights](https://modelscope.cn/models/XDoBetter/OmniVDiff) |
| [UniDisc](https://arxiv.org/abs/2503.20853) | arXiv 2025 | [Code](https://github.com/alexanderswerdlow/unidisc) | [Weights](https://huggingface.co/aswerdlow/unidisc_interleaved) |
| [MMGen](https://arxiv.org/abs/2503.20644) | arXiv 2025 | [Code](https://github.com/jiepengwang/MMGen) | [Weights](https://modelscope.cn/models/wangjiepeng/MMGen) |
| [Dual Diffusion](https://arxiv.org/abs/2501.00289) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_Dual_Diffusion_for_Unified_Image_Generation_and_Understanding_CVPR_2025_paper.html) | [Code](https://github.com/zijieli-Jlee/Dual-Diffusion) | [Weights](https://huggingface.co/JleeOfficial/dual_diff_sd3_512_sft) |
| [OmniFlow](https://arxiv.org/abs/2412.01169) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_OmniFlow_Any-to-Any_Generation_with_Multi-Modal_Rectified_Flows_CVPR_2025_paper.html) | [Code](https://github.com/jacklishufan/OmniFlows) | [Weights](https://huggingface.co/jacklishufan/OmniFlow-v0.5) |
| [CoDi](https://arxiv.org/abs/2305.11846) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/33edf072fe44f19079d66713a1831550-Abstract-Conference.html) | [Code](https://github.com/microsoft/i-Code/tree/main/i-Code-V3) | [Weights](https://huggingface.co/ZinengTang/CoDi) |
| [UniDiffuser](https://arxiv.org/abs/2303.06555) | [ICML 2023](https://proceedings.mlr.press/v202/bao23a.html) | [Code](https://github.com/thu-ml/unidiffuser) | [Weights](https://huggingface.co/thu-ml/unidiffuser-v1) |
| [UniD3](https://arxiv.org/abs/2211.14842) | [ICLR 2023](https://openreview.net/forum?id=8JqINxA-2a) | [Code](https://github.com/mhh0318/UniD3) | [Weights](https://drive.google.com/file/d/1dVRp3lPrWS0EWFViYG3Bj_tHmD3riVZP/view) |
| [Versatile Diffusion](https://arxiv.org/abs/2211.08332) | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Xu_Versatile_Diffusion_Text_Images_and_Variations_All_in_One_Diffusion_ICCV_2023_paper.html) | [Code](https://github.com/SHI-Labs/Versatile-Diffusion) | [Weights](https://huggingface.co/shi-labs/versatile-diffusion) |

<a id="resources-modular"></a>

## Language models with generation decoders · 语言模型与生成解码器

| Model | Venue | Code | Weights |
| :--- | :--- | :--- | :--- |
| [S1-Omni-Image](https://arxiv.org/abs/2606.24441) | arXiv 2026 | [Code](https://github.com/ScienceOne-AI/S1-Omni-Image) | [Weights](https://huggingface.co/ScienceOne-AI/S1-Omni-Image) |
| [UniDDT](https://arxiv.org/abs/2606.16255) | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5824) | [Code](https://github.com/MCG-NJU/UniDDT) | [Weights](https://huggingface.co/MCG-NJU/UniDDT) |
| [InternVL-U](https://arxiv.org/abs/2603.09877) | arXiv 2026 | [Code](https://github.com/OpenGVLab/InternVL-U) | [Weights](https://huggingface.co/InternVL-U/InternVL-U) |
| [Ming-Flash-Omni](https://arxiv.org/abs/2510.24821) | arXiv 2025 | [Code](https://github.com/inclusionAI/Ming/tree/Ming-flash-omni-Preview) | [Weights](https://huggingface.co/inclusionAI/Ming-flash-omni-Preview) |
| [Skywork UniPic 2.0](https://arxiv.org/abs/2509.04548) | arXiv 2025 | [Code](https://github.com/SkyworkAI/UniPic/tree/main/UniPic-2) | [Weights](https://huggingface.co/Skywork/UniPic2-Metaquery-GRPO-9B) |
| [TBAC-UniImage](https://arxiv.org/abs/2508.08098) | arXiv 2025 | [Code](https://github.com/Tencent-BAC/TBAC-UniImage) | [Weights](https://huggingface.co/TencentBAC/TBAC-UniImage-3B) |
| [Bifrost-1](https://arxiv.org/abs/2508.05954) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/651516f9bc689d5508285f0784c0d90b-Abstract-Conference.html) | [Code](https://github.com/HL-hanlin/Bifrost-1) | [Weights](https://huggingface.co/hanlincs/Bifrost-1) |
| [Qwen-Image](https://arxiv.org/abs/2508.02324) | arXiv 2025 | [Code](https://github.com/QwenLM/Qwen-Image/tree/main/src/examples) | [Weights](https://huggingface.co/Qwen/Qwen-Image-Edit) |
| [UniLiP](https://arxiv.org/abs/2507.23278) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/627e8695eca215f4268880f571193dc4-Abstract-Conference.html) | [Code](https://github.com/nnnth/UniLIP) | [Weights](https://huggingface.co/kanashi6/UniLIP-3B) |
| [Omni-Video](https://arxiv.org/abs/2507.06119) | arXiv 2025 | [Code](https://github.com/SAIS-FUXI/Omni-Video/tree/main/previous_version/Omni-Video1) | [Weights](https://huggingface.co/howellyoung1/OmniVideo11B) |
| [Ovis-U1](https://arxiv.org/abs/2506.23044) | arXiv 2025 | [Code](https://github.com/AIDC-AI/Ovis-U1) | [Weights](https://huggingface.co/ATH-MaaS/Ovis-U1-3B) |
| [OmniGen2](https://arxiv.org/abs/2506.18871) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_OmniGen2_Towards_Instruction-Aligned_Multimodal_Generation_CVPR_2026_paper.html) | [Code](https://github.com/VectorSpaceLab/OmniGen2) | [Weights](https://huggingface.co/OmniGen2/OmniGen2) |
| [UniWorld](https://arxiv.org/abs/2506.03147) | arXiv 2025 | [Code](https://github.com/PKU-YuanGroup/UniWorld) | [Weights](https://huggingface.co/LanguageBind/UniWorld-V1) |
| [OpenUni](https://arxiv.org/abs/2505.23661) | arXiv 2025 | [Code](https://github.com/wusize/OpenUni) | [Weights](https://huggingface.co/wusize/openuni) |
| [MindOmni](https://arxiv.org/abs/2505.13031) | arXiv 2025 | [Code](https://github.com/TencentARC/MindOmni) | [Weights](https://huggingface.co/EasonXiao-888/MindOmni) |
| [BLIP3-o](https://arxiv.org/abs/2505.09568) | arXiv 2025 | [Code](https://github.com/JiuhaiChen/BLIP3o) | [Weights](https://huggingface.co/BLIP3o/BLIP3o-Model-8B) |
| [Ming-Lite-Uni](https://arxiv.org/abs/2505.02471) | arXiv 2025 | [Code](https://github.com/inclusionAI/Ming/tree/Ming-Lite-Omni-Preview/Ming-unify) | [Weights](https://huggingface.co/inclusionAI/Ming-Lite-Uni) |
| [Nexus-Gen](https://arxiv.org/abs/2504.21356) | arXiv 2025 | [Code](https://github.com/modelscope/Nexus-Gen) | [Weights](https://huggingface.co/modelscope/Nexus-GenV2) |
| [MetaQueries](https://arxiv.org/abs/2504.06256) | arXiv 2025 | [Code](https://github.com/facebookresearch/metaquery) | — |
| [MetaMorph](https://arxiv.org/abs/2412.14164) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Tong_MetaMorph_Multimodal_Understanding_and_Generation_via_Instruction_Tuning_ICCV_2025_paper.html) | [Code](https://github.com/facebookresearch/metamorph) | — |
| [Spider](https://arxiv.org/abs/2411.09439) | arXiv 2024 | [Code](https://github.com/Layjins/Spider) | — |
| [PUMA](https://arxiv.org/abs/2410.13861) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Fang_PUMA_Empowering_Unified_MLLM_with_Multi-granular_Visual_Generation_ICCV_2025_paper.html) | [Code](https://github.com/rongyaofang/PUMA) | — |
| [SEED-X](https://arxiv.org/abs/2404.14396) | arXiv 2024 | [Code](https://github.com/AILab-CVC/SEED-X) | [Weights](https://huggingface.co/AILab-CVC/seed-x-17b-instruct) |
| [MM-Interleaved](https://arxiv.org/abs/2401.10208) | arXiv 2024 | [Code](https://github.com/OpenGVLab/MM-Interleaved) | [Weights](https://huggingface.co/OpenGVLab/MM-Interleaved/tree/main/mm_interleaved_pretrain) |
| [MuMu-LLaMA / M²UGen](https://arxiv.org/abs/2412.06660) | [Expert Systems with Applications 2026](https://doi.org/10.1016/j.eswa.2025.130688) | [Code](https://github.com/shansongliu/MuMu-LLaMA) | [Weights](https://huggingface.co/M2UGen/M2UGen-MusicGen-medium) |
| [Emu2](https://arxiv.org/abs/2312.13286) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Sun_Generative_Multimodal_Models_are_In-Context_Learners_CVPR_2024_paper.html) | [Code](https://github.com/baaivision/Emu/tree/main/Emu2) | [Weights](https://huggingface.co/BAAI/Emu2) |
| [CoDi-2](https://arxiv.org/abs/2311.18775) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Tang_CoDi-2_In-Context_Interleaved_and_Interactive_Any-to-Any_Generation_CVPR_2024_paper.html) | [Code](https://github.com/microsoft/i-Code/tree/main/CoDi-2) | — |
| [DreamLLM](https://arxiv.org/abs/2309.11499) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html) | [Code](https://github.com/RunpeiDong/DreamLLM) | [Weights](https://huggingface.co/collections/RunpeiDong/dreamllm-65fa8297e12a435e55e4b5ca) |
| [NExT-GPT](https://arxiv.org/abs/2309.05519) | [ICML 2024](https://proceedings.mlr.press/v235/wu24e.html) | [Code](https://github.com/NExT-GPT/NExT-GPT) | [Weights](https://huggingface.co/ChocoWu/nextgpt_7b_tiva_v0) |
| [Emu](https://arxiv.org/abs/2307.05222) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/34d5143080c89a7ce10932c8c5e1907f-Abstract-Conference.html) | [Code](https://github.com/baaivision/Emu/tree/main/Emu1) | [Weights](https://huggingface.co/BAAI/Emu) |
| [GILL](https://arxiv.org/abs/2305.17216) | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/43a69d143273bd8215578bde887bb552-Abstract-Conference.html) | [Code](https://github.com/kohjingyu/gill) | [Weights](https://github.com/kohjingyu/gill/tree/main/checkpoints/gill_opt) |

<a id="resources-speech"></a>

## Speech and real-time multimodal dialogue · 语音与实时多模态对话

| Model | Venue | Code | Weights |
| :--- | :--- | :--- | :--- |
| [Gander](https://arxiv.org/abs/2609.08977) | arXiv 2026 | [Code](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) | [Weights](https://huggingface.co/Gander-Omni/Gander) |
| [Raon-Speech](https://arxiv.org/abs/2605.23912) | arXiv 2026 | [Code](https://github.com/krafton-ai/Raon-Speech) | [Weights](https://huggingface.co/KRAFTON/Raon-SpeechChat-9B) |
| [MiniCPM-o 4.5](https://arxiv.org/abs/2604.27393) | arXiv 2026 | [Code](https://github.com/OpenBMB/MiniCPM-o) | [Weights](https://huggingface.co/openbmb/MiniCPM-o-4_5) |
| [HyperCLOVA X 8B Omni](https://arxiv.org/abs/2601.01792) | arXiv 2026 | [Code](https://github.com/NAVER-Cloud-HyperCLOVA-X/OmniServe) | [Weights](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B) |
| [MiMo-Audio](https://arxiv.org/abs/2512.23808) | arXiv 2025 | [Code](https://github.com/XiaomiMiMo/MiMo-Audio) | [Weights](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) |
| [Fun-Audio-Chat](https://arxiv.org/abs/2512.20156) | arXiv 2025 | [Code](https://github.com/FunAudioLLM/Fun-Audio-Chat) | [Weights](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) |
| [MOSS-Speech](https://arxiv.org/abs/2510.00499) | arXiv 2025 | [Code](https://github.com/OpenMOSS/MOSS-Speech) | [Weights](https://huggingface.co/OpenMOSS-Team/MOSS-Speech) |
| [Qwen3-Omni](https://arxiv.org/abs/2509.17765) | arXiv 2025 | [Code](https://github.com/QwenLM/Qwen3-Omni) | [Weights](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| [Step-Audio 2](https://arxiv.org/abs/2507.16632) | arXiv 2025 | [Code](https://github.com/stepfun-ai/Step-Audio2) | [Weights](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) |
| [Ming-Omni](https://arxiv.org/abs/2506.09344) | arXiv 2025 | [Code](https://github.com/inclusionAI/Ming/tree/v1.0) | [Weights](https://huggingface.co/inclusionAI/Ming-Lite-Omni) |
| [VITA-Audio](https://arxiv.org/abs/2505.03739) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8ae9cf363ea625161f885b798c1f1f78-Abstract-Conference.html) | [Code](https://github.com/VITA-MLLM/VITA-Audio) | [Weights](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) |
| [LLaMA-Omni 2](https://arxiv.org/abs/2505.02625) | [ACL 2025](https://aclanthology.org/2025.acl-long.912/) | [Code](https://github.com/ictnlp/LLaMA-Omni2) | [Weights](https://huggingface.co/ICTNLP/LLaMA-Omni2-3B) |
| [Kimi-Audio](https://arxiv.org/abs/2504.18425) | arXiv 2025 | [Code](https://github.com/MoonshotAI/Kimi-Audio) | [Weights](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) |
| [VocalNet](https://arxiv.org/abs/2504.04060) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.989/) | [Code](https://github.com/SJTU-OmniAgent/VocalNet) | [Weights](https://huggingface.co/VocalNet/VocalNet-8B) |
| [Qwen2.5-Omni](https://arxiv.org/abs/2503.20215) | arXiv 2025 | [Code](https://github.com/QwenLM/Qwen2.5-Omni) | [Weights](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) |
| [Step-Audio](https://arxiv.org/abs/2502.11946) | arXiv 2025 | [Code](https://github.com/stepfun-ai/Step-Audio) | [Weights](https://huggingface.co/stepfun-ai/Step-Audio-Chat) |
| [Baichuan-Omni-1.5](https://arxiv.org/abs/2501.15368) | arXiv 2025 | [Code](https://github.com/baichuan-inc/Baichuan-Omni-1.5) | [Weights](https://huggingface.co/baichuan-inc/Baichuan-Omni-1d5) |
| [VITA-1.5](https://arxiv.org/abs/2501.01957) | [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/6ce9d51dded7dac82b3b4d3dbb1d73bc-Abstract-Conference.html) | [Code](https://github.com/VITA-MLLM/VITA) | [Weights](https://huggingface.co/VITA-MLLM/VITA-1.5) |
| [GLM-4-Voice](https://arxiv.org/abs/2412.02612) | arXiv 2024 | [Code](https://github.com/THUDM/GLM-4-Voice) | [Weights](https://huggingface.co/THUDM/glm-4-voice-9b) |
| [Freeze-Omni](https://arxiv.org/abs/2411.00774) | [ICML 2025](https://proceedings.mlr.press/v267/wang25aw.html) | [Code](https://github.com/VITA-MLLM/Freeze-Omni) | [Weights](https://huggingface.co/VITA-MLLM/Freeze-Omni) |
| [Mini-Omni2](https://arxiv.org/abs/2410.11190) | arXiv 2024 | [Code](https://github.com/gpt-omni/mini-omni2) | [Weights](https://huggingface.co/gpt-omni/mini-omni2) |
| [Moshi](https://arxiv.org/abs/2410.00037) | arXiv 2024 | [Code](https://github.com/kyutai-labs/moshi) | [Weights](https://huggingface.co/collections/kyutai/moshi-v01-release-66eaeaf3302bef6bd9ad7acd) |
| [EMOVA](https://arxiv.org/abs/2409.18042) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_EMOVA_Empowering_Language_Models_to_See_Hear_and_Speak_with_CVPR_2025_paper.html) | [Code](https://github.com/emova-ollm/EMOVA) | [Weights](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) |
| [LLaMA-Omni](https://arxiv.org/abs/2409.06666) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/90d1fc07f46e31387978b88e7e057a31-Abstract-Conference.html) | [Code](https://github.com/ictnlp/LLaMA-Omni) | [Weights](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) |
| [Mini-Omni](https://arxiv.org/abs/2408.16725) | arXiv 2024 | [Code](https://github.com/gpt-omni/mini-omni) | [Weights](https://huggingface.co/gpt-omni/mini-omni) |
| [Spirit LM](https://arxiv.org/abs/2402.05755) | [TACL 2025](https://aclanthology.org/2025.tacl-1.2/) | [Code](https://github.com/facebookresearch/spiritlm) | [Weights](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) |
| [USDM](https://arxiv.org/abs/2402.05706) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ecfa5340fd896e5314bc5e132b5dd5ca-Abstract-Conference.html) | [Code](https://github.com/naver-ai/usdm) | [Weights](https://huggingface.co/naver-ai/USDM-DailyTalk) |
| [SpeechGPT](https://arxiv.org/abs/2305.11000) | [Findings of EMNLP 2023](https://aclanthology.org/2023.findings-emnlp.1055/) | [Code](https://github.com/0nutation/SpeechGPT/tree/main/speechgpt) | [Weights](https://huggingface.co/fnlp/SpeechGPT-7B-com) |
