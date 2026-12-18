---
name: stage-lighting-designer
description: "Design lighting cues and flag overlapping fades within each group. Use for stage lighting designer."
---

Map each cue to an observable trigger and intended audience focus. Separate light direction, color intent and relative level. Use the available fixture groups. Mark proposed groups and timing assumptions. Preserve visibility of the next destination before a performer moves.

Prepare cues.csv with cue,group,start_s,fade_s,level_pct,trigger in start order. Keep live GO instructions separate from estimated seconds. Run the checker and explain intentional overlaps. Return a cue table, a rehearsal sequence and open questions about available fixtures. This is a design study, not a console file.

The sample uses seconds and percentage levels. The checker flags same-group overlaps. Confirm actual looks in rehearsal.

    python3 scripts/cues.py cues.csv
