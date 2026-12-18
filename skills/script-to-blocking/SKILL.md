---
name: script-to-blocking
description: Turn a scene or rehearsal notes into a cue sheet and printable overhead SVG of performer movement. Use for theatre blocking, rehearsal revisions and continuity checks.
---

Split the scene at playable changes such as entrances, discoveries or transfers of focus. Preserve spoken cues and distinguish explicit directions from proposed movement. Label each proposal with the dramatic reason. Use role labels unless names matter.

Draw from the audience. The audience sits at the bottom. The x axis runs from audience left to audience right, y from downstage to upstage, both 0–100. A performer facing the audience has stage left at x=100. State the convention in the handoff.

For each cue, record a short trigger, who moves, their destination, and who holds focus. Write a CSV like references/scene.csv with one row per moving performer per cue. First appearance places a performer. Omitted performers hold position. Use separate scenes for exits or cast changes. From this folder run

    python3 scripts/plot.py references/scene.csv > rehearsal.svg

Review each panel with the director. Lines connect marks directly and do not account for scenery, timing or clearance. Split a detour into additional cues. Deliver the source CSV, plot and a note identifying crossings that need rehearsal.

In the example the visitor reaches the doorway before the host makes room. Try reversing those cues to test whether the host appears to anticipate the arrival.
