# 舞台运镜规划 · Stage Camera Director

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

按时间提供三维机位坐标，单位为秒和米。脚本估算两点间直线速度，视线遮挡需另行检查。

```text
$stage-camera-director 比较两段运镜的速度，标出超过每秒2米的片段，给出调整建议。
```

## How to use

Plan camera moves and measure travel speed between stage marks.

Read second and xyz for each camera mark. Ask which subject must remain visible. Break moves into holds, tracks and cuts. Check straight-line speeds against the supplied budget and label proposed lens choices. Review obstructions in the scene before calling a route clear.

```text
$stage-camera-director Plan camera moves and measure travel speed between stage marks. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
