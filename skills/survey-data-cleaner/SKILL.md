---
name: survey-data-cleaner
description: Validate survey scales and reverse specified items. Use for Survey Data Cleaner tasks.
---

Use the survey codebook to establish scale endpoints and reverse keys. Confirm that each item uses the same scale. Keep raw records intact. Report missing and invalid items separately and never silently impute them.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
