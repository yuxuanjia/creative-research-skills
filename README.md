# Creative Research Skills

**13 个双语 Codex 技能 · 13 bilingual Codex skills**
[HeyNancyLab](https://github.com/yuxuanjia) · [安装与使用 / Quick start](#quick-start) · [测试 / Tests](#tests)

从一场戏的走位到一张图的证据，再到一次产品发布。点击技能名称，查看中英文步骤、输入要求和可复制的提示词。

Choose a task below for a Chinese and English guide with inputs, example prompts and expected results.

## 创意技术 · Creative technology

| Skill | 中文 | English |
|---|---|---|
| [`stage-design-to-3d`](skills/stage-design-to-3d/) | 舞美设计转三维场景 | Stage Design to 3D |
| [`stage-lighting-designer`](skills/stage-lighting-designer/) | 舞台灯光设计 | Stage Lighting Designer |
| [`script-to-blocking`](skills/script-to-blocking/) | 剧本转走位图 | Script to Blocking |
| [`storyboard-to-remotion`](skills/storyboard-to-remotion/) | 分镜转程序化视频 | Storyboard to Remotion |
| [`app-to-promo`](skills/app-to-promo/) | 应用宣传分镜 | App to Promo |

## 学术科研 · Academic research

| Skill | 中文 | English |
|---|---|---|
| [`academic-figure-review`](skills/academic-figure-review/) | 论文图表审读 | Academic Figure Review |
| [`chart-data-audit`](skills/chart-data-audit/) | 图表取数核验 | Chart Data Audit |
| [`reviewer-response`](skills/reviewer-response/) | 审稿回复 | Reviewer Response |
| [`research-reproducibility`](skills/research-reproducibility/) | 研究复现检查 | Research Reproducibility |

## 独立开发 · Indie development

| Skill | 中文 | English |
|---|---|---|
| [`app-store-localization`](skills/app-store-localization/) | 商店文案本地化 | App Store Localization |
| [`app-screenshot-builder`](skills/app-screenshot-builder/) | 商店截图制作 | App Screenshot Builder |
| [`prd-to-test-cases`](skills/prd-to-test-cases/) | 需求转验收用例 | PRD to Test Cases |
| [`app-release-review`](skills/app-release-review/) | 上架材料检查 | App Release Review |

## Quick start

将选中的技能文件夹完整复制到 Codex 技能目录。下面以剧本走位为例。已有同名技能时，请先比较两个版本。

Copy the whole skill folder into your Codex skills directory. The example below installs one skill on macOS or Linux and leaves existing copies untouched.

```sh
git clone https://github.com/yuxuanjia/creative-research-skills.git
cd creative-research-skills
name=script-to-blocking
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
test -e "$dest/$name" || cp -R "skills/$name" "$dest/$name"
```

新建会话，用英文或中文输入下列任一提示词。
Start a new session and try either prompt.

```text
$script-to-blocking 门响后访客走近，主人让路。按观众视角画三张走位图。
$script-to-blocking A visitor approaches after a knock. The host steps aside. Draw three blocking diagrams.
```

### 示例 · From a scene to three cues

<img src="skills/script-to-blocking/references/rehearsal.svg" width="320" alt="A visitor approaches and the host steps aside"/>

橙色代表新位置，绿色代表停留。[查看示例数据](skills/script-to-blocking/references/scene.csv)。
Orange marks indicate a new position. Green marks indicate a hold.

## Tests

十个技能附带 Python 辅助脚本，仅使用标准库。其余三个通过工作指引完成。视频预览另需 Remotion 项目。
Ten skills include Python 3.9+ helpers using only the standard library. Three use instructions alone. The video preview requires a Remotion project.

```sh
python3 -B -m unittest discover -s tests -v
```

示例使用虚构信息。请在本地处理敏感素材。
Examples use fictional data. Keep confidential inputs local.
