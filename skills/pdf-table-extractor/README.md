# PDF 表格提取 · PDF Table Extractor

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

按页提取带边框的文本表格。无表格的页面也会记录，扫描件需另做 OCR。

```text
$pdf-table-extractor 提取所有带框线的表格并保留页码，标出需要人工检查的页面。
```

## How to use

Extract ruled PDF tables with page and table identifiers.

Pass the local PDF path. For batches run once per file and retain source names. Inspect merged cells, repeated headers, footnotes and decimal signs against the page. Treat empty pages as review items. Export a CSV per confirmed table if requested.

```text
$pdf-table-extractor Extract ruled PDF tables with page and table identifiers. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder. Install pdfplumber first with `python3 -m pip install pdfplumber`. 需先安装 pdfplumber。

```sh
python3 scripts/run.py references/sample.pdf
```

[示例输入 / Input](references/sample.pdf) · [运行结果 / Output](references/result.json)
