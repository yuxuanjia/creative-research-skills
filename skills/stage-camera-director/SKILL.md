---
name: stage-camera-director
description: Plan camera moves and measure travel speed between stage marks. Use for Stage Camera Director tasks.
---

Read second and xyz for each camera mark. Ask which subject must remain visible. Break moves into holds, tracks and cuts. Check straight-line speeds against the supplied budget and label proposed lens choices. Review obstructions in the scene before calling a route clear.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
