# 商店截图制作 · App Screenshot Builder

[全部技能 / All skills](../../README.md) · 独立开发 · Indie development · [SKILL.md](SKILL.md)

## 中文使用方法

将真实界面与短标题排成等比例商店展示图。

1. 附脱敏截图、标题、输出尺寸和语言。默认保留完整界面。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$app-screenshot-builder 用这张截图制作一张1320×2868展示图，标题为“记住上次买价”，不要裁掉操作按钮。
```

## How to use

Compose a store graphic from an actual screen and a short headline.

1. Attach a redacted screen, headline, canvas dimensions and language. Keep the full UI visible.
2. Attach the material in Codex and adapt the prompt below.

```text
$app-screenshot-builder Compose a 1320×2868 graphic titled “Remember the last price”. Keep all controls visible.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

先放入脱敏截图 `screen.png`。Supply a redacted `screen.png` first.

```sh
python3 scripts/layout.py screen.png "Remember the last price" 1320 2868 > preview.svg
```

请先准备自己的 screen.png。输出是嵌入完整原图的 SVG，源图须先脱敏。导出 PNG 前检查字体、边缘和尺寸。

Supply your own redacted screen.png. The SVG embeds the entire PNG. Inspect typography, margins and dimensions before exporting a raster image.
