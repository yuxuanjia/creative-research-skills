---
name: app-release-review
description: Review iOS release materials for inconsistent app and extension versions, incomplete localized store listings and unsupported product claims. Use before submitting an app update or preparing a review handoff.
---

Read the release build metadata, current screenshots, listing copy and supplied test notes. Keep credentials, real records, signing material and personal contact details out of shared reports. Work locally. This review does not submit a release.

Use references/example.json as the manifest schema. Record actual resolved build values, each supplied locale, and a separate claim for each testable promise. Use a screenshot filename, test case or precise UI path as evidence. Leave uncertain fields blank.

    python3 scripts/review.py references/example.json

The fictional fixture flags three issues and exits 1. Exit 0 indicates the supplied fields passed the simple checks. The script cannot open links, prove a claim or certify store compliance.

Inspect evidence manually. Compare the same workflow across locales and distinguish manual entry from automated retrieval. For example, if the user scans a barcode and types a price, replace “扫码自动查全网最低价” with “扫码识别商品，手动记录本次价格” only when both steps are shown.

Return a short table of issue, evidence, proposed correction and verification step. Separate observed mismatches from open questions. For platform rules, consult current official documentation and cite the relevant page. Never infer approval from the checklist.
