# Contributing · 参与维护

Suggest a paper, a public model release, or a correction through an [issue](https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models/issues) or pull request. Include a primary source and the specific change.

For coverage checks we cross-reference the [Show Lab reading list](https://github.com/showlab/Awesome-Unified-Multimodal-Models), the [unified and omni sections in OpenEnvision](https://github.com/OpenEnvision/Awesome-Multimodal-Modeling#4-unified-multimodal-models-umms) and the references in [this Findings of ACL survey](https://aclanthology.org/2026.findings-acl.1853/). Follow each candidate to the original paper, proceedings or author release before adding its details.

## Adding a paper

1. Check that the work interprets multimodal inputs and generates a non-text modality. Include a sentence describing the mechanism, the inputs it reads and the outputs it generates. Identify any task-specific checkpoints or external decoders that affect reproduction.
2. Add one record per distinct paper to the model list (`papers`) or the research guide (`studies`) in `data/catalog.json`. Put work whose primary contribution is a representation, training study or inference method in the research guide. A paper has one entry across the two lists. Use the year of the first public paper or model release for the year index. Link the paper and, when published, the publisher or official conference record. Use the preprint year for an arXiv venue label. A new checkpoint for the same paper can go in the release guide.
3. Link the authors’ actual implementation and the matching released checkpoint separately. Leave unverified fields empty. Indicate a restricted or partial release in the English and Chinese notes. Use modality tags for supported inputs or outputs and the interleaved tag for mixed sequences described in the paper.
4. Choose the main architecture family and add a short reading note in both languages. Set the catalog update date when changing its contents, then run the commands below.

```sh
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
```

The builder updates both homepages, the paper catalogs and the modality, year and resource indexes. The model release and benchmark guides are maintained directly in `docs/releases` and `docs/benchmarks`.

提交时请附论文原文、正式发表记录、作者实现或模型卡，并说明需要新增或修正什么。代码与权重分别核对。若论文与公开权重的能力不同，请在中英文说明中写清楚。
