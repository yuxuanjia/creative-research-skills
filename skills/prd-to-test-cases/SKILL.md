---
name: prd-to-test-cases
description: Translate product requirements into observable acceptance tests and check traceability from requirement IDs to test cases. Use for product QA planning before a release.
---

Read the PRD and identify distinct observable behaviors. Assign stable IDs linked to headings or source paragraphs. Record the IDs in a separate inventory before drafting cases. Preserve ambiguities as questions. Do not guess time zones, persistence, rounding or payment behavior.

For each requirement describe starting state, action and an expected visible or measurable outcome. Include realistic boundary, cancellation and recovery cases where relevant. Record observed results only after a real run. Mark planned cases unrun. Keep one requirement per row and one unique case ID per row.

Use references/cases.csv as a template and run from this folder

    python3 scripts/coverage.py references/ids.txt references/cases.csv

Report unmapped requirements and incomplete rows. A mapped requirement is not proof that a feature works. Review the cases against the original text and return the CSV, a risk-ordered test plan and unresolved product decisions.

Example requirements: R1 compares two prices for the same size. R2 prevents a direct price comparison when sizes differ. If unit conversion is unspecified, ask about it separately.
