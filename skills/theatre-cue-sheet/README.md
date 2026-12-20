# 演出提示表 · Theatre Cue Sheet

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供编号、部门、触发台词、相对秒数和准备时长。按执行时间排序，将提前准备提示与正式执行提示分开。

```text
$theatre-cue-sheet 合并灯光和布景提示，保留开场前需要准备的动作。
```

## How to use

Merge lighting, sound and scenery cues into a running order.

Read cue ID, department, trigger, GO time and standby lead in seconds. Keep separate cues for departments sharing a trigger. Preserve negative standby times as pre-show work. Return a running order plus unresolved timing conflicts for rehearsal.

```text
$theatre-cue-sheet Merge lighting, sound and scenery cues into a running order. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
