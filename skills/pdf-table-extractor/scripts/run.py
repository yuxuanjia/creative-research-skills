""" Extract ruled PDF tables with page and table identifiers. """
import json
import sys
from pathlib import Path
import pdfplumber

def analyze(data):
    pages = []
    with pdfplumber.open(data) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            pages.append(dict(page=page.page_number, tables=tables, review=not tables))
    return pages


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(path), ensure_ascii=False, indent=2, allow_nan=False))
