# 用户反馈分组 · Product Feedback Clustering

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供匿名反馈与相似度阈值，检查相似文本分组和未归类意见。只适合小批量初筛。

```text
$product-feedback-clustering 按文本相似度分组，保留低频问题，说明哪些分组可能有误。
```

## How to use

Group similar feedback with character bigram overlap.

Use redacted comments. Review connected components of bigram Jaccard similarity and inspect pairs linked only through a third comment. Keep rare high-impact reports visible. Split contradictions and assign a product owner only if supplied.

```text
$product-feedback-clustering Group similar feedback with character bigram overlap. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
