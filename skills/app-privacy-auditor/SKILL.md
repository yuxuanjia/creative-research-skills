---
name: app-privacy-auditor
description: Compare observed data flows with stated privacy practices. Use for App Privacy Auditor tasks.
---

Compare only supplied category and purpose labels. Capture local processing, transmissions and retention as separate evidence in the manual review. Ask for missing SDK details. Report inventory differences, without drawing legal conclusions or inferring behavior from permissions alone.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
