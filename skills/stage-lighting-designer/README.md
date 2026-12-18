# 舞台灯光设计 · Stage Lighting Designer

[全部技能 / All skills](../../README.md) · 创意技术 · Creative technology · [SKILL.md](SKILL.md)

## 中文使用方法

按戏剧情境编排灯光变化，检查同组灯的渐变是否重叠。

1. 提供场景节拍、灯组和起始状态。没有实测时间时标注估值。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$stage-lighting-designer 门响后让焦点从庭院移到门口，给出灯光提示表并检查渐变冲突。
```

## How to use

Design lighting cues and flag overlapping fades within each group.

1. Supply scene beats, available groups and initial levels. Label estimated timings.
2. Attach the material in Codex and adapt the prompt below.

```text
$stage-lighting-designer Shift focus from the garden to the door at the knock. Draft a cue sheet and check for overlapping fades.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/cues.py cues.csv
```

示例时间以秒为单位，亮度为百分比。脚本只查同组渐变，实际效果需现场确认。

The sample uses seconds and percentage levels. The checker flags same-group overlaps. Confirm actual looks in rehearsal.
