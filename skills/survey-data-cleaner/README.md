# 问卷清洗 · Survey Data Cleaner

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

给定量表上下限、反向题编号和答卷。保留空值，标记越界数据和重复编号，不擅自删行。

```text
$survey-data-cleaner 核查1至5分的答卷，反向计分 Q2，列出异常记录。
```

## How to use

Validate survey scales and reverse specified items.

Use the survey codebook to establish scale endpoints and reverse keys. Confirm that each item uses the same scale. Keep raw records intact. Report missing and invalid items separately and never silently impute them.

```text
$survey-data-cleaner Validate survey scales and reverse specified items. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
