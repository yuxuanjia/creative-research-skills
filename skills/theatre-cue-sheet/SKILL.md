---
name: theatre-cue-sheet
description: Merge lighting, sound and scenery cues into a running order. Use for Theatre Cue Sheet tasks.
---

Read cue ID, department, trigger, GO time and standby lead in seconds. Keep separate cues for departments sharing a trigger. Preserve negative standby times as pre-show work. Return a running order plus unresolved timing conflicts for rehearsal.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
