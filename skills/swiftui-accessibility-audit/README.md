# SwiftUI 无障碍审查 · SwiftUI Accessibility Audit

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供 SwiftUI 片段。检查仅图标按钮和固定字体线索，最后用 VoiceOver 与大字号实测。

```text
$swiftui-accessibility-audit 找出可能缺少朗读名称的图标和固定字号，生成真机测试清单。
```

## How to use

Flag SwiftUI controls for manual accessibility testing.

Read a source excerpt and flag suspicious patterns with line numbers. Inspect multiline modifiers and parent labels before classifying a defect. Include a VoiceOver traversal and large text test plan. A clean scan does not prove accessibility.

```text
$swiftui-accessibility-audit Flag SwiftUI controls for manual accessibility testing. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
