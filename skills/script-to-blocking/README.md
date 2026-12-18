# 剧本转走位图 · Script to Blocking

[全部技能 / All skills](../../README.md) · 创意技术 · Creative technology · [SKILL.md](SKILL.md)

## 中文使用方法

把动作提示转成排练走位表和舞台俯视图。

1. 粘贴一场戏，列出人物、出入口与不可穿越的布景。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$script-to-blocking 访客从左后方走到门口，主人向右让路。按观众视角画三张走位图。
```

## How to use

Map stage directions to a cue sheet and overhead SVG.

1. Paste a scene and list roles, entrances and fixed scenery.
2. Attach the material in Codex and adapt the prompt below.

```text
$script-to-blocking A visitor approaches the door from the back left. The host steps right. Draw three diagrams from the audience perspective.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/plot.py references/scene.csv > rehearsal.svg
```

打开 rehearsal.svg，橙色表示新位置，绿色表示停留。

Open rehearsal.svg. Orange shows a new position and green shows a hold.
