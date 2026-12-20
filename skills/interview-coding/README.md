# 访谈编码 · Interview Coding

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供已获准分析的访谈片段、需替换的标识符和编码词典。脚本只替换清单中的文本，公开前仍需人工复核。

```text
$interview-coding 把指定人名替换为代号，给出候选主题，再检查反例。
```

## How to use

Redact listed identifiers and suggest qualitative codes.

Work locally with approved excerpts. Replace explicitly listed identifiers before assigning provisional keyword codes. Check context for negation, indirect identification and contradictory evidence. Keep the identity key separate. Never treat keyword matches as a finished thematic analysis.

```text
$interview-coding Redact listed identifiers and suggest qualitative codes. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
