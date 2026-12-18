---
name: storyboard-to-remotion
description: "Convert shot durations into a frame plan and a Remotion title-card preview. Use for storyboard to remotion."
---

Keep each shot editable. Use shots.csv with title and seconds. Convert cumulative durations to frames before taking differences. Check first frame, both sides of each cut and the final frame. The sample renders silent title cards. Preserve the supplied order and use actual footage only when provided.

In a Remotion 4 TypeScript project with JSON imports enabled, copy Storyboard.tsx and timeline.json side by side. Import {Storyboard} from './Storyboard' in the root and mount <Storyboard /> alongside existing compositions. Use a unique composition ID. Drive motion with local frames. Preview before rendering. Return the plan, component and any requested render, reporting exactly what ran.

The example yields 300 frames. Copy Storyboard.tsx and timeline.json into an existing Remotion project. Import the named Storyboard export and add <Storyboard /> to the root. Replace the copied timeline.json when editing shots.

    python3 scripts/timeline.py shots.csv 30 > preview.json
