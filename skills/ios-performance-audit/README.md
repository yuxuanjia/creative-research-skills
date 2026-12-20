# iOS 性能分析 · iOS Performance Audit

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供同设备同场景的帧耗时列表和目标刷新率，比较中位数与第95百分位耗时。

```text
$ios-performance-audit 按60Hz帧预算分析这组耗时，并给出下一步排查建议。
```

## How to use

Summarize frame times and count missed frame budgets.

Separate traces by device, thermal conditions, build and workload. Read frame durations in milliseconds. Use nearest rank for p95. Identify outliers and suggest a profiler experiment before assigning a cause. Budget exceedances do not directly count dropped frames.

```text
$ios-performance-audit Summarize frame times and count missed frame budgets. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
