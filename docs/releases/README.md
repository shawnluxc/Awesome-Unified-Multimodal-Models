# Model releases · 模型发布

[English home](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models) · [中文首页](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/zh) · [All papers with code or weights / 全部实现与权重](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/tree/main/docs/resources)

The examples below distinguish what a paper demonstrated from what the released checkpoint or hosted model can produce. “Video” can mean a recording the model watches, a source of training frames, or a clip that it generates. The direction matters.

同样写着「支持视频」，可能表示能看视频回答问题，也可能表示能生成视频。下面按具体版本列出可核对的输入与输出。

## Models with downloadable weights · 可下载权重

| Model | Input → output | Which release to use / 版本说明 |
| :--- | :--- | :--- |
| **BAGEL** | Image + instruction → answer or edited image. Text → image. | Compare answering and editing with the same BAGEL-7B-MoT checkpoint. 可用同一权重先问图，再编辑图中对象。[Code](https://github.com/ByteDance-Seed/Bagel) · [Weights](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT) |
| **Emu3.5** | Interleaved text and images → text and images. | The general checkpoint supports interleaving. Emu3.5-Image specializes in image output. 复现图文交错示例应选通用版。[General weights and examples](https://huggingface.co/BAAI/Emu3.5) |
| **Qwen2.5-Omni** | Text, image, audio or video → text or speech. | Run a spoken answer to a video question. 视频是输入，语音是可选输出。[Code](https://github.com/QwenLM/Qwen2.5-Omni) · [7B weights](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) |
| **Lance** | Image or video + instruction → answer, edited image or edited video. Text → image or video. | The authors trained the released checkpoint on video generation at up to 480p and 12 fps. 视频既可作为输入，也可作为输出。[Code](https://github.com/bytedance/Lance) · [Weights](https://huggingface.co/bytedance-research/Lance) |
| **SenseNova-U1.6** | Image and text → text, images or interleaved responses. | The November 2026 checkpoint adds native self-correction through interleaved generation. 作为 U1.5 后续权重单列，论文条目仍指向相应技术报告。[Release notes](https://github.com/OpenSenseNova/SenseNova-U1/blob/main/docs/u1.6_model.md) · [Weights](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT) |
| **Beers** | Text and images → text answers or RGB images, including edits. | The [SFT weights](https://huggingface.co/ernie-research/Beers-sft) support both understanding and generation without a separate VAE. [Base](https://huggingface.co/ernie-research/Beers-base) and [CPT](https://huggingface.co/ernie-research/Beers-cpt) are earlier checkpoints of the same work. 三个训练阶段分开发布，单个 SFT 权重即可做问答和生图。[Training code](https://github.com/ernie-research/Beers) |
| **WeGen2** | Text and reference images → RGB images. | The [public BF16 weights](https://huggingface.co/GrayShine/WeGen2) and [inference code](https://github.com/WeChatCV/WeGen2) focus on generation, editing and composition; visual QA and text decoding are experimental. 视频帧用于训练，不等于支持视频输出；提示词增强器独立且可选。 |
| **Moshi** | Streaming speech → streaming speech. | Two audio streams let the model listen and speak concurrently. 可测试抢话、停顿和对话轮次切换。[Code](https://github.com/kyutai-labs/moshi) · [Weights](https://huggingface.co/kyutai/moshiko-pytorch-bf16) |

## Hosted model examples · 闭源模型示例

These are capabilities documented for named releases. A product interface may combine several models or tools. Internal architectures are recorded only where the developer describes them.

| Release | Documented behavior / 已披露能力 | Source |
| :--- | :--- | :--- |
| **GPT-4o image generation** · 2025 | Can use an uploaded image and earlier turns to generate and refine an image. 能参考用户上传的图片，并在多轮对话中调整结果。 | [OpenAI release](https://openai.com/index/introducing-4o-image-generation/) |
| **Gemini 2.5 Flash Image** · 2025 | Blends multiple reference images and supports targeted natural-language edits. 可结合多张参考图并按指令局部编辑。 | [Google release](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/) |
| **Gemini 3.1 Flash Image** · 2026 | The model card documents text and image inputs and text and image outputs. 开发者模型卡列明了输入和输出模态，便于与只输出图片的接口区分。 | [Google DeepMind model card](https://deepmind.google/models/model-cards/gemini-3-1-flash-image/) |

## Two release details worth checking · 两个容易忽略的版本差异

- **Chameleon.** The paper demonstrates mixed text and image generation. Meta disabled image output in its public release. 公开版仍可用于图文理解。[Paper](https://arxiv.org/abs/2405.09818) · [Meta release](https://ai.meta.com/blog/meta-fair-research-new-releases/)
- **Emu3.** Gen and Chat are task-specific checkpoints. Stage1 can both generate and caption images. 复现时请记录使用了 Stage1、Gen 还是 Chat。[Code and model table](https://github.com/baaivision/Emu3)
