---
name: statistical-results-checker
description: Check denominators, rounded percentages and interval bounds. Use for Statistical Results Checker tasks.
---

Read numerator, denominator, displayed percentage, decimal places and interval endpoints. Check that counts share a population and percentages are unweighted. Use decimal half-up rounding. Report possible mismatches and exclusions. Do not infer significance or validate a statistical model from these checks.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
