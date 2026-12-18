# 研究复现检查 · Research Reproducibility

[全部技能 / All skills](../../README.md) · 学术科研 · Academic research · [SKILL.md](SKILL.md)

## 中文使用方法

记录输入文件指纹、运行环境与复现实验的差异。

1. 列出可检查的文件、复现命令、目标结果和允许的误差。
2. 在 Codex 中附上材料，按实际情况修改下面的示例。

```text
$research-reproducibility 为样例数据生成校验清单，比较两次结果，标明未实际运行的步骤。
```

## How to use

Record file hashes, the execution environment and differences between runs.

1. List the files in scope, reproduction command, expected outputs and tolerances.
2. Attach the material in Codex and adapt the prompt below.

```text
$research-reproducibility Hash the sample inputs and compare two runs. Identify any steps that remain untested.
```

## 本地示例 · Local example

在本技能目录运行 · Run from this skill folder with Python 3.9+.

```sh
python3 scripts/manifest.py SKILL.md README.md > hashes.json
```

示例只为本目录两份文件计算 SHA-256。清单相同只能说明文件内容一致。

The example hashes two local files with SHA-256. Matching hashes establish file identity only.
