# 应用隐私核对 · App Privacy Auditor

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

输入经过核实的数据流清单与披露清单，按数据类别和用途列出差异。请勿上传用户记录。

```text
$app-privacy-auditor 核对本地处理和外发数据的披露差异，列明仍需要确认的证据。
```

## How to use

Compare observed data flows with stated privacy practices.

Compare only supplied category and purpose labels. Capture local processing, transmissions and retention as separate evidence in the manual review. Ask for missing SDK details. Report inventory differences, without drawing legal conclusions or inferring behavior from permissions alone.

```text
$app-privacy-auditor Compare observed data flows with stated privacy practices. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
