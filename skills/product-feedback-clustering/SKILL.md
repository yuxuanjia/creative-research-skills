---
name: product-feedback-clustering
description: Group similar feedback with character bigram overlap. Use for Product Feedback Clustering tasks.
---

Use redacted comments. Review connected components of bigram Jaccard similarity and inspect pairs linked only through a third comment. Keep rare high-impact reports visible. Split contradictions and assign a product owner only if supplied.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
