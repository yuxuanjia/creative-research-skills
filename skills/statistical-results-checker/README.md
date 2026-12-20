# 统计结果核对 · Statistical Results Checker

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供人数、总数、百分比精度与区间上下限。重新计算并列出不一致的表格行。

```text
$statistical-results-checker 核对表格百分比和区间方向，注明舍入方法。
```

## How to use

Check denominators, rounded percentages and interval bounds.

Read numerator, denominator, displayed percentage, decimal places and interval endpoints. Check that counts share a population and percentages are unweighted. Use decimal half-up rounding. Report possible mismatches and exclusions. Do not infer significance or validate a statistical model from these checks.

```text
$statistical-results-checker Check denominators, rounded percentages and interval bounds. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
