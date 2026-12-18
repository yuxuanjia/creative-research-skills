"""Compare a reviewer request inventory with the reply register."""
from collections import Counter
import csv
import sys


def check(ids, rows):
    expected = Counter(i.strip() for i in ids if i.strip())
    if not expected:
        raise ValueError("Empty request inventory")
    seen = Counter()
    for row in rows:
        key = row["id"].strip()
        seen[key] += 1
        if key not in expected:
            yield f"Unknown ID: {key}"
        if row["status"] not in ("revised", "declined"):
            yield f"Unresolved: {key}"
        elif not row["response"].strip() or not row["evidence"].strip():
            yield f"Incomplete response or evidence: {key}"
    for key in expected:
        if not seen[key]:
            yield f"Missing: {key}"
        if seen[key] > 1 or expected[key] > 1:
            yield f"Duplicate: {key}"


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig") as ids, open(
        sys.argv[2], encoding="utf-8-sig", newline=""
    ) as replies:
        flags = list(check(ids, csv.DictReader(replies)))
    print("\n".join(flags) or "All IDs accounted for")
    sys.exit(bool(flags))
