# Creative Research Skills

Seven Codex skills from [HeyNancyLab](https://theatre.heynancylab.com/). Each folder includes instructions and a worked example.

| Skill | Starting point | Deliverable |
|---|---|---|
| [stage-design-to-3d](skills/stage-design-to-3d/SKILL.md) | 舞美参考图或文字描述 | 空间拆解、可交互场景与机位检查 |
| [app-to-promo](skills/app-to-promo/SKILL.md) | 产品截图与操作顺序 | 可静音理解的分镜、时间轴与验收方案 |
| [chart-data-audit](skills/chart-data-audit/SKILL.md) | 图表取数 CSV、可选的参考数据 | 缺失区间、覆盖率、误差 |
| [app-release-review](skills/app-release-review/SKILL.md) | 版本信息、商店文案与功能证据 | 版本冲突、材料缺口、文案修订建议 |
| [script-to-blocking](skills/script-to-blocking/SKILL.md) | 剧本、排练笔记 | 走位提示表与 SVG 舞台俯视图 |
| [reviewer-response](skills/reviewer-response/SKILL.md) | 审稿意见、稿件修订记录 | 逐条回复与遗漏检查 |
| [prd-to-test-cases](skills/prd-to-test-cases/SKILL.md) | 产品需求文档 | 验收用例与需求覆盖表 |

### From a scene to three rehearsal cues

<img src="skills/script-to-blocking/references/rehearsal.svg" width="360" alt="Visitor approaches and host steps aside"/>

Orange marks indicate a new position. Green marks indicate a hold. [Edit the scene CSV](skills/script-to-blocking/references/scene.csv) and regenerate with the command below.

```sh
python3 skills/script-to-blocking/scripts/plot.py skills/script-to-blocking/references/scene.csv > rehearsal.svg
```

### Installation

Copy the desired folder from `skills/` to `~/.codex/skills/`. Start a new session and invoke it by name.

- `$stage-design-to-3d 把月门、曲桥、亭子做成可行走的 Three.js 灰模，保留回望视角。`
- `$app-to-promo 用这三张截图规划一条 15 秒竖版短片，说明两次购买如何比价。`

Examples use fictional inputs. The skills run in the host agent and include no app source or user data.

## Try the checks locally

Five skills include Python 3.9+ scripts with no third-party dependencies.

```sh
python3 -B -m unittest discover -s tests -v
python3 skills/app-release-review/scripts/review.py skills/app-release-review/references/example.json
```

The second command intentionally reports three issues and exits 1. For a curve example, save the following as `sample.csv` and run `python3 skills/chart-data-audit/scripts/audit.py sample.csv`.

```csv
x,recovered_y
0,2
1,
2,5
```

Expected result: two of three rows have data. Accuracy remains unknown without a reference.
