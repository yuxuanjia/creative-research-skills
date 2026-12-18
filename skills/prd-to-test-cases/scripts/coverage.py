"""Count complete acceptance scenarios per requirement."""
import csv
import sys


def coverage(ids, rows):
    counts = {i.strip(): 0 for i in ids if i.strip()}
    if not counts:
        raise ValueError("No requirement IDs")
    seen = set()
    for row in rows:
        case = row["case"].strip()
        req = row["requirement"].strip()
        if not case or case in seen or req not in counts:
            raise ValueError(f"Invalid case or requirement: {case} / {req}")
        if not all((row[k] or "").strip() for k in ("given", "action", "expected")):
            raise ValueError(f"Empty test step: {case}")
        seen.add(case)
        counts[req] += 1
    return counts


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig") as ids, open(
        sys.argv[2], encoding="utf-8-sig", newline=""
    ) as cases:
        report = coverage(ids, csv.DictReader(cases))
    for key, count in report.items():
        print(f"{key}: {count} planned cases")
    sys.exit(0 if all(report.values()) else 1)
