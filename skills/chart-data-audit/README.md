# 图表取数核验 · Chart Data Audit

[全部技能 / All skills](../../README.md) · 学术科研 · Academic research · [SKILL.md](SKILL.md)

## 中文使用方法

定位曲线缺口，在有参考值时计算误差。

1. 提供 x,recovered_y 两列的 CSV。可附 x,y 参考表，保持两表单位一致。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$chart-data-audit 比较两个文件，报告覆盖率、缺失区间和平均绝对误差，保留断点。
```

## How to use

Find gaps in digitized curves and measure error against known values.

1. Supply a CSV with x,recovered_y and optionally a reference with x,y in matching units.
2. Attach the material in Codex and adapt the prompt below.

```text
$chart-data-audit Compare both files. Report coverage, gaps and mean absolute error without filling missing points.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
printf 'x,recovered_y\n0,2\n1,\n2,5\n' > sample.csv
python3 scripts/audit.py sample.csv
```

示例3行中有2行可用。另加 --reference truth.csv 可比较已知数据。

Two of three rows contain data. Add --reference truth.csv for a known reference.
