---
name: spatial-asset-auditor
description: Estimate texture budgets and flag duplicate asset content. Use for Spatial Asset Auditor tasks.
---

Use the supplied asset inventory and compare identical digests. Estimate one base RGBA8 level per unique file. Exclude mipmaps, compressed formats and render targets from this estimate. Verify actual allocations in a renderer before recommending deletions.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
