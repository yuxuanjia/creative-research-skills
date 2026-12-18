# 需求转验收用例 · PRD to Test Cases

[全部技能 / All skills](../../README.md) · 独立开发 · Indie development · [SKILL.md](SKILL.md)

## 中文使用方法

将需求映射到操作步骤、预期结果与覆盖表。

1. 提供需求原文和边界条件，注明还未确定的规则。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$prd-to-test-cases 针对同规格比价和不同规格提示生成用例，检查遗漏，未运行的用例标为待测。
```

## How to use

Trace product requirements to acceptance scenarios and expected outcomes.

1. Supply requirements, boundary conditions and unresolved decisions.
2. Attach the material in Codex and adapt the prompt below.

```text
$prd-to-test-cases Cover same-size comparisons and mismatched sizes. Flag missing cases and mark unexecuted tests as unrun.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/coverage.py references/ids.txt references/cases.csv
```

R1 对应两条用例，R2 对应一条。覆盖表不证明测试已经执行。

R1 maps to two cases and R2 to one. Coverage does not establish execution.
