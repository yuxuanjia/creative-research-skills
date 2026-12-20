---
name: pdf-table-extractor
description: Extract ruled PDF tables with page and table identifiers. Use for PDF Table Extractor tasks.
---

Pass the local PDF path. For batches run once per file and retain source names. Inspect merged cells, repeated headers, footnotes and decimal signs against the page. Treat empty pages as review items. Export a CSV per confirmed table if requested.

Inspect the supplied evidence and preserve the original files. Read references/sample.pdf for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.pdf

Install pdfplumber first with `python3 -m pip install pdfplumber`. 需先安装 pdfplumber。

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
