# 商店文案本地化 · App Store Localization

[全部技能 / All skills](../../README.md) · 独立开发 · Indie development · [SKILL.md](SKILL.md)

## 中文使用方法

适配不同地区的商店文案，检查占位符与自定字数预算。

1. 提供原文、目标地区、术语表及各字段的字符预算。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$app-store-localization 把“手动记录每次买价”改写成美式英语和日语，各限24个字符，保留手动录入的含义。
```

## How to use

Adapt store copy across locales and check placeholders and length budgets.

1. Provide the source listing, target locales, glossary and field budgets.
2. Attach the material in Codex and adapt the prompt below.

```text
$app-store-localization Localize “手动记录每次买价” for en-US and ja-JP within 24 characters each. Preserve the manual entry meaning.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/compare.py copy.csv
```

示例用自定的24字符预算。脚本按 Unicode 码点计数，检查简单占位符，实际商店限制需另行核对。

The example uses a custom budget of 24 Unicode code points. The helper checks simple placeholders. Verify storefront limits separately.
