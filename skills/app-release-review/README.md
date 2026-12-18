# 上架材料检查 · App Release Review

[全部技能 / All skills](../../README.md) · 独立开发 · Indie development · [SKILL.md](SKILL.md)

## 中文使用方法

核查主应用与扩展的版本、商店字段和功能证据。

1. 提供版本信息、各语言文案和截图清单，去除账号和签名材料。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$app-release-review 对照截图核查“扫码自动查价”，列出哪些承诺缺少证据。
```

## How to use

Check app and extension versions, listing fields and feature evidence.

1. Provide versions, localized copy and a screenshot inventory. Remove credentials and signing files.
2. Attach the material in Codex and adapt the prompt below.

```text
$app-release-review Check the automatic price lookup claim against the screenshots and flag unsupported promises.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/review.py references/example.json
```

示例包含三个待确认项，预期退出码为 1。

The example has three review items. Expect exit code 1.
