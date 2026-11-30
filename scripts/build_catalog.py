"""Build the English and Chinese reading lists from the verified paper records."""
import argparse
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/shawnluxc/Awesome-Unified-Multimodal-Models"
TREE = REPO + "/tree/main/"
MARKERS = ("<!-- catalog:start -->", "<!-- catalog:end -->")
TAGS = {"image": "图像", "video": "视频", "audio": "音频与语音",
        "interleaved": "交错序列", "editing": "编辑"}


STUDY_TOPICS = {
    "representation": ("Visual representations and tokenizers", "视觉表征与分词器"),
    "training": ("Training and transfer", "训练与能力迁移"),
    "reasoning": ("Interleaved reasoning and inference", "交错推理与推断"),
}


def link(label, url):
    return f"[{label}]({url})"


def anchor(identifier):
    return f'<a id="{identifier}"></a>'


def validate(data):
    date.fromisoformat(data["updated"])
    families = {item["id"] for item in data["families"]}
    seen_titles, seen_urls, seen_names = set(), set(), set()
    for p in data["papers"] + data["studies"]:
        for key in ("name", "title", "venue", "paper", "en", "zh"):
            if not p[key].strip():
                raise ValueError(f"Missing {key} for {p}")
        for key, seen in (("title", seen_titles), ("paper", seen_urls), ("name", seen_names)):
            value = p[key].casefold()
            if value in seen:
                raise ValueError(f"Duplicate {key}: {p[key]}")
            seen.add(value)
        if type(p["year"]) is not int or p["year"] > int(data["updated"][:4]):
            raise ValueError(f"Invalid year for {p['name']}")
        for key in ("paper", "venue_url", "code", "weights"):
            url = p[key]
            if url and (urlsplit(url).scheme != "https" or not urlsplit(url).netloc):
                raise ValueError(f"Invalid {key} for {p['name']}")
        if p["venue"] != "arXiv" and not p["venue_url"]:
            raise ValueError(f"Missing publication evidence for {p['name']}")
        if p["venue"] == "arXiv" and not arxiv_number(p):
            raise ValueError(f"Missing arXiv record for {p['name']}")
    for p in data["papers"]:
        if p["family"] not in families or not p["tags"] or set(p["tags"]) - TAGS.keys():
            raise ValueError(f"Invalid model taxonomy for {p['name']}")
    if {s["topic"] for s in data["studies"]} != set(STUDY_TOPICS):
        raise ValueError("Unknown or empty research study topic")
    if len(families) != len(data["families"]) or families != {p["family"] for p in data["papers"]}:
        raise ValueError("Missing or repeated family")


def arxiv_number(p):
    match = re.search(r"arxiv\.org/abs/(\d{4}\.\d+)", p["paper"])
    return match.group(1) if match else ""


def date_order(p):
    return (p["year"], arxiv_number(p), p["name"].casefold())


def venue(p):
    if p["venue"] == "arXiv":
        return "arXiv " + str(2000 + int(arxiv_number(p)[:2]))
    return link(p["venue"], p["venue_url"])


def resources(p, lang):
    items = [link(label, p[key]) for key, label in
             (("code", "Code" if lang == "en" else "代码"),
              ("weights", "Weights" if lang == "en" else "权重")) if p[key]]
    return " · ".join(items) or "—"


def table(headers, rows):
    return ["| " + " | ".join(str(c).replace("|", r"\|") for c in row) + " |"
            for row in [headers, [":---"] * len(headers), *rows]]


def nav():
    return " · ".join([link("English", REPO), link("中文首页", TREE + "docs/zh"),
                       link("Releases / 模型", TREE + "docs/releases"),
                       link("Benchmarks / 评测", TREE + "docs/benchmarks")])


def topic_url(lang, key):
    path = "docs/catalog" if lang == "en" else "docs/zh/catalog"
    return TREE + path + "#family-" + key


def topic_table(data, lang):
    counts = Counter(p["family"] for p in data["papers"])
    rows = [[link(f[lang], topic_url(lang, f["id"])), str(counts[f["id"]]), f["q_" + lang]]
            for f in data["families"]]
    return table(["Architecture", "Papers", "Reading question"] if lang == "en" else
                 ["架构方向", "论文数", "阅读问题"], rows)


def indexes(data, lang):
    years = sorted({p["year"] for p in data["papers"]}, reverse=True)
    modes = [link(k.title() if lang == "en" else v, TREE + "docs/modalities#tag-" + k)
             for k, v in TAGS.items()]
    chronology = [link(str(y), TREE + f"docs/years#year-{y}") for y in years]
    return [("**By modality or task**　" if lang == "en" else "**按模态或任务**　") + " · ".join(modes),
            "", ("**First public release**　" if lang == "en" else "**按首次公开年份**　") + " · ".join(chronology)]


def homepage(data, lang):
    ps = data["papers"]
    en = lang == "en"
    codes = sum(bool(p["code"]) for p in ps)
    weights = sum(bool(p["weights"]) for p in ps)
    count = (f"**{len(ps)} model papers** · {codes} with author code · {weights} with model weights" if en else
             f"**{len(ps)} 篇模型论文** · {codes} 篇有作者代码 · {weights} 篇有模型权重")
    lines = ["## " + ("Papers by architecture" if en else "按架构找论文"), "",
             count + " · " + data["updated"], "", *topic_table(data, lang), "", *indexes(data, lang)]
    label = (f"{len(data['studies'])} companion papers on representation, training and reasoning" if en else
             f"另读 {len(data['studies'])} 篇视觉表征、训练与推理论文")
    lines.extend(["", link(label, TREE + "docs/studies")])
    picks = [next(p for p in ps if p["name"] == name) for name in data["reading_picks"]]
    rows = [[link(p["name"], p["paper"]), venue(p), p[lang]] for p in picks]
    lines.extend(["", "## " + ("Recent reading picks" if en else "近期值得读"), "",
                  *table(["Model", "Venue", "What to look for"] if en else ["模型", "发表渠道", "读什么"], rows)])
    return lines


def topic_guide(data, lang):
    en = lang == "en"
    lines = ["# " + ("Papers by architecture" if en else "按架构找论文"), "", nav(), "",
             "Each paper has one primary family. Open the modality index for overlapping capabilities." if en else
             "每篇论文按主要设计归入一个架构方向，也可以按多种模态交叉查找。", "",
             *topic_table(data, lang), "", *indexes(data, lang)]
    for family in data["families"]:
        key = family["id"]
        group = [p for p in data["papers"] if p["family"] == key]
        rows = [[link(p["title"], p["paper"]), venue(p), resources(p, lang)] for p in group]
        lines.extend(["", anchor("family-" + key), "", "## " + family[lang], "", family["q_" + lang], "",
                      *table(["Paper", "Venue", "Resources"] if en else ["论文", "发表渠道", "复现资源"], rows),
                      "", "<details>", "<summary>" + ("Reading notes and release details" if en else
                      "逐篇阅读笔记与发布说明") + "</summary>", ""])
        for p in group:
            lines.append(f"- **{p['name']}** — {p[lang]}")
        lines.extend(["", "</details>"])
    return lines


def index_page(data, view):
    ps = data["papers"]
    if view == "modalities":
        title = "By modality and task · 按模态与任务"
        intro = ("Tags cover inputs or outputs demonstrated in the work. Interleaving can occur in the input or output. "
                 "Check each reading note for direction and the release guide for checkpoint-specific support. "
                 "标签适用于论文涉及的输入或输出，具体方向见条目说明。")
        groups = [("tag-" + k, k.title() + " · " + v, [p for p in ps if k in p["tags"]]) for k, v in TAGS.items()]
    elif view == "years":
        title = "By first public release · 按首次公开年份"
        intro = ("Grouped by the first public paper or model release. The venue column shows the publication year. "
                 "按论文或模型的首次公开年份分组，发表渠道列另行注明会议或期刊年份。")
        groups = [(f"year-{y}", str(y), [p for p in ps if p["year"] == y])
                  for y in sorted({p["year"] for p in ps}, reverse=True)]
    else:
        title = "Author code and model weights · 作者代码与权重"
        intro = ("Links point to an author implementation or released model, which can require an access request. "
                 "A dash means a matching link has yet to be verified. "
                 "权重可能需要申请。某些公开版本仅实现论文的部分能力，详见逐篇说明。")
        groups = [("resources-" + f["id"], f["en"] + " · " + f["zh"],
                   [p for p in ps if p["family"] == f["id"] and (p["code"] or p["weights"])])
                  for f in data["families"]]
    lines = ["# " + title, "", nav(), "", intro, "",
             " · ".join(link(name, "#" + key) for key, name, _ in groups)]
    for key, name, group in groups:
        rows = []
        for p in group:
            if view == "resources":
                rows.append([link(p["name"], p["paper"]), venue(p),
                             link("Code", p["code"]) if p["code"] else "—",
                             link("Weights", p["weights"]) if p["weights"] else "—"])
            else:
                rows.append([link(p["name"], p["paper"]), venue(p), resources(p, "en"), p["en"]])
        headers = ["Model", "Venue", "Code", "Weights"] if view == "resources" else ["Model", "Venue", "Resources", "Reading note"]
        lines.extend(["", anchor(key), "", "## " + name, "", *table(headers, rows)])
    return lines


def study_guide(studies):
    lines = ["# Representation, training and reasoning · 视觉表征、训练与推理", "", nav(), "",
             "These papers study components, training objectives or inference strategies. "
             "Each work appears once across this guide and the model catalog. "
             "这里按研究问题收录论文，和主目录中的模型论文分别计数。", "",
             " · ".join(link(en + " · " + zh, "#study-" + key) for key, (en, zh) in STUDY_TOPICS.items())]
    for key, (en, zh) in STUDY_TOPICS.items():
        rows = []
        for p in studies:
            if p["topic"] == key:
                rows.append([link(p["name"], p["paper"]), venue(p), resources(p, "en"),
                             p["en"] + "<br>" + p["zh"]])
        lines.extend(["", anchor("study-" + key), "", f"## {en} · {zh}", "",
                      *table(["Paper", "Venue", "Resources", "Reading note · 阅读笔记"], rows)])
    lines.extend(["", "## Surveys · 综述", "",
                  "For a taxonomy of architectures, objectives and representations, read "
                  + link("Towards Unified Multimodal Large Language Models", "https://aclanthology.org/2026.findings-acl.1853/")
                  + " (Findings of ACL 2026). For the vision–language literature, see "
                  + link("Unified Multimodal Understanding and Generation Models", "https://arxiv.org/abs/2505.02567")
                  + "."])
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if published Markdown is out of date")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
    validate(data)
    data["papers"].sort(key=date_order, reverse=True)
    studies = sorted(data["studies"], key=date_order, reverse=True)
    outputs = {"docs/studies/README.md": "\n".join(study_guide(studies)) + "\n"}
    for lang, home, catalog in (("en", "README.md", "docs/catalog/README.md"),
                                ("zh", "docs/zh/README.md", "docs/zh/catalog/README.md")):
        content = (ROOT / home).read_text(encoding="utf-8")
        start, end = MARKERS
        if content.count(start) != 1 or content.count(end) != 1 or content.index(start) > content.index(end):
            raise ValueError(f"Incorrect catalog markers in {home}")
        before, rest = content.split(start)
        _, after = rest.split(end)
        outputs[home] = before + start + "\n\n" + "\n".join(homepage(data, lang)) + "\n\n" + end + after
        outputs[catalog] = "\n".join(topic_guide(data, lang)) + "\n"
    for view in ("modalities", "years", "resources"):
        outputs[f"docs/{view}/README.md"] = "\n".join(index_page(data, view)) + "\n"
    stale = []
    for name, content in outputs.items():
        path = ROOT / name
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        if args.check:
            stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Regenerate: " + ", ".join(stale))


if __name__ == "__main__":
    main()
