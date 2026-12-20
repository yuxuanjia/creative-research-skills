# 回归测试规划 · Release Regression Planner

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供变更路径与模块测试规则。汇总相关用例，并保留没有规则覆盖的文件。

```text
$release-regression-planner 根据本次改动选择回归用例，列出还没有测试映射的文件。
```

## How to use

Map changed paths to regression tests and uncovered files.

Read changed paths from the release diff and explicit glob-to-test rules. Match with Python fnmatchcase, where a star can span directories. Include old and new paths for renames. Ask about dependencies and shared modules. Report selected tests and unmapped paths separately from execution status.

```text
$release-regression-planner Map changed paths to regression tests and uncovered files. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
