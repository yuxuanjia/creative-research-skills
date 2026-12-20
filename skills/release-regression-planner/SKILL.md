---
name: release-regression-planner
description: Map changed paths to regression tests and uncovered files. Use for Release Regression Planner tasks.
---

Read changed paths from the release diff and explicit glob-to-test rules. Match with Python fnmatchcase, where a star can span directories. Include old and new paths for renames. Ask about dependencies and shared modules. Report selected tests and unmapped paths separately from execution status.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
