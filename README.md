# Creative Research Skills

[HeyNancyLab](https://github.com/yuxuanjia) · [Quick start](#quick-start) · [Tests](#tests)

## Creative technology

| Skill | What it does |
|---|---|
| [`stage-design-to-3d`](skills/stage-design-to-3d/) | Build a navigable Three.js stage from a reference image or brief. |
| [`stage-lighting-designer`](skills/stage-lighting-designer/) | Plan lighting cues and check for overlapping fades. |
| [`script-to-blocking`](skills/script-to-blocking/) | Turn stage directions into a cue sheet and overhead diagrams. |
| [`storyboard-to-remotion`](skills/storyboard-to-remotion/) | Convert shot durations into a Remotion timeline and title cards. |
| [`app-to-promo`](skills/app-to-promo/) | Plan a silent product demo from app screenshots. |
| [`stage-camera-director`](skills/stage-camera-director/) | Plan camera moves and measure travel speed between stage marks. |
| [`theatre-cue-sheet`](skills/theatre-cue-sheet/) | Merge lighting, sound and scenery cues into a running order. |
| [`spatial-asset-auditor`](skills/spatial-asset-auditor/) | Estimate texture budgets and flag duplicate asset content. |

## Academic research

| Skill | What it does |
|---|---|
| [`academic-figure-review`](skills/academic-figure-review/) | Compare figures, captions and source tables. |
| [`chart-data-audit`](skills/chart-data-audit/) | Measure missing data and errors in digitized curves. |
| [`reviewer-response`](skills/reviewer-response/) | Draft replies and flag unanswered reviewer comments. |
| [`research-reproducibility`](skills/research-reproducibility/) | Record file hashes and compare research runs. |
| [`survey-data-cleaner`](skills/survey-data-cleaner/) | Validate survey scales and reverse specified items. |
| [`interview-coding`](skills/interview-coding/) | Redact listed identifiers and suggest qualitative codes. |
| [`statistical-results-checker`](skills/statistical-results-checker/) | Check denominators, rounded percentages and interval bounds. |
| [`pdf-table-extractor`](skills/pdf-table-extractor/) | Extract ruled PDF tables with page and table identifiers. |

## Indie development

| Skill | What it does |
|---|---|
| [`app-store-localization`](skills/app-store-localization/) | Adapt listing copy and check placeholders and length limits. |
| [`app-screenshot-builder`](skills/app-screenshot-builder/) | Frame a screenshot with a headline in an SVG layout. |
| [`prd-to-test-cases`](skills/prd-to-test-cases/) | Map requirements to acceptance tests and flag gaps. |
| [`app-release-review`](skills/app-release-review/) | Check build versions, listing fields and evidence for product claims. |
| [`ios-performance-audit`](skills/ios-performance-audit/) | Summarize frame times and count missed frame budgets. |
| [`swiftui-accessibility-audit`](skills/swiftui-accessibility-audit/) | Flag SwiftUI controls for manual accessibility testing. |
| [`app-privacy-auditor`](skills/app-privacy-auditor/) | Compare observed data flows with stated privacy practices. |
| [`product-feedback-clustering`](skills/product-feedback-clustering/) | Group similar feedback with character bigram overlap. |
| [`release-regression-planner`](skills/release-regression-planner/) | Map changed paths to regression tests and uncovered files. |

## Quick start

Copy the whole skill folder into your Codex skills directory. The example below installs one skill on macOS or Linux and leaves existing copies untouched.

```sh
git clone https://github.com/yuxuanjia/creative-research-skills.git
cd creative-research-skills
name=script-to-blocking
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
test -e "$dest/$name" || cp -R "skills/$name" "$dest/$name"
```

Start a new session and try this prompt.

```text
$script-to-blocking A visitor approaches after a knock. The host steps aside. Draw three blocking diagrams.
```

### From a scene to three cues

<img src="skills/script-to-blocking/references/rehearsal-en.svg" width="320" alt="A visitor approaches and the host steps aside"/>

Orange marks indicate a new position. Green marks indicate a hold.

## Tests

Of 25 skills, 21 use Python standard-library helpers, one requires pdfplumber and three use instructions alone. The video preview requires a Remotion project.

```sh
python3 -m pip install pdfplumber
python3 -B -m unittest discover -s tests -v
```

Examples use fictional data. Keep confidential inputs local.
