# 审稿回复 · Reviewer Response

[全部技能 / All skills](../../README.md) · 学术科研 · Academic research · [SKILL.md](SKILL.md)

## 中文使用方法

拆分复合意见，追踪每条回复和修订证据。

1. 提供匿名化意见、修订前后段落和可核实的页码。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$reviewer-response 把审稿人2的第三条拆成两项，区分已修改和待实验的内容，起草英文回复。
```

## How to use

Split reviewer requests and track replies against manuscript changes.

1. Supply anonymized comments, before-and-after passages and verified locations.
2. Attach the material in Codex and adapt the prompt below.

```text
$reviewer-response Split reviewer 2’s third comment into two requests. Draft replies distinguishing completed edits from pending experiments.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/check.py references/ids.txt references/replies.csv
```

示例特意留下 R1.2，预期退出码为 1。

The fixture leaves R1.2 pending. Exit code 1 is expected.
