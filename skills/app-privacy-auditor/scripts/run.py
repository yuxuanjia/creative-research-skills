""" Compare observed data flows with stated privacy practices. """
import json
import sys
from pathlib import Path


def analyze(data):
    def pairs(rows):
        if any(len(row) != 2 for row in rows):
            raise ValueError("Expected category and purpose pairs")
        return {tuple(row) for row in rows}
    actual, stated = pairs(data["observed"]), pairs(data["declared"])
    return dict(unlisted=sorted(actual-stated), needs_evidence=sorted(stated-actual))


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
