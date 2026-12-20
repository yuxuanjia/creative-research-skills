---
name: ios-performance-audit
description: Summarize frame times and count missed frame budgets. Use for iOS Performance Audit tasks.
---

Separate traces by device, thermal conditions, build and workload. Read frame durations in milliseconds. Use nearest rank for p95. Identify outliers and suggest a profiler experiment before assigning a cause. Budget exceedances do not directly count dropped frames.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
