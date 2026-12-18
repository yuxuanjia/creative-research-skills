"""Check literal placeholders and requested length budgets in bilingual copy."""
import csv
import re
import sys
from collections import Counter

TOKEN = re.compile(r"\{[\w.-]+\}|%(?:\d+\$)?[@ds]")


def compare(rows):
    seen = set()
    for row in rows:
        key = row["locale"].strip(), row["field"].strip()
        if key in seen or not all(key):
            raise ValueError("Missing or duplicate locale/field")
        seen.add(key)
        source, text = row["source"], row["target"]
        if not source.strip() or not text.strip():
            yield key, "missing copy"
        if Counter(TOKEN.findall(source)) != Counter(TOKEN.findall(text)):
            yield key, "placeholder mismatch"
        if row["limit"] and len(text) > int(row["limit"]):
            yield key, f"{len(text)} characters exceeds requested budget"
    if not seen:
        raise ValueError("Empty listing")


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        issues = list(compare(csv.DictReader(f)))
    for key, message in issues:
        print(*key, message)
    print(len(issues), "issues")
    sys.exit(bool(issues))
