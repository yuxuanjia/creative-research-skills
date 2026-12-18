# 分镜转程序化视频 · Storyboard to Remotion

[全部技能 / All skills](../../README.md) · 创意技术 · Creative technology · [SKILL.md](SKILL.md)

## 中文使用方法

把镜头时长换算为连续帧区间，生成可预览的字幕样片。

1. 按顺序提供镜头名、秒数和帧率。要用实景画面时附素材路径。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$storyboard-to-remotion 按30帧制作穿门2.5秒、过桥4秒、回望3.5秒的静音分镜样片。
```

## How to use

Convert shot durations into a frame plan and a Remotion title-card preview.

1. List ordered shot titles, seconds and fps. Include asset paths for footage.
2. Attach the material in Codex and adapt the prompt below.

```text
$storyboard-to-remotion Make a silent 30 fps board with 2.5 seconds for the gate, 4 for the bridge and 3.5 for the reverse view.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/timeline.py shots.csv 30 > preview.json
```

示例生成300帧。将 Storyboard.tsx 和 timeline.json 复制到已有 Remotion 项目，在根组件中加入 `<Storyboard />`。改分镜后用新 JSON 替换副本中的 timeline.json。

The example yields 300 frames. Copy Storyboard.tsx and timeline.json into an existing Remotion project. Import the named Storyboard export and add `<Storyboard />` to the root. Replace the copied timeline.json when editing shots.
