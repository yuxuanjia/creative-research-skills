---
name: reviewer-response
description: Draft point-by-point responses to peer reviewers and check coverage against the decision letter and manuscript changes. Use for journal revisions and rebuttal audits.
---

Preserve reviewer numbering. Split compound requests into stable IDs like R2.3a and R2.3b. Keep editor requests separate. Record each ID once per line in ids.txt before drafting. Keep confidential manuscripts, identities and unpublished findings local.

For every ID identify what would settle the question. Compare the old and new manuscript where available. For a completed revision, give the specific change, a verified section or line range and a short excerpt. For disagreement, state the evidence, explain the consequence and identify any clarification made. Mark unresolved items pending. Never report an unrun experiment as completed.

Draft in the requested language, mirroring the journal format. For the audit CSV use columns id,status,response,evidence. Status is revised, declined or pending. Run from this directory

    python3 scripts/check.py references/ids.txt references/replies.csv

The example includes a deliberately pending request. Resolve flags or explain them to the author. The checker tests coverage and presence of evidence fields. Read the actual cited passage before recommending submission. Deliver a response letter and separate internal action list.
