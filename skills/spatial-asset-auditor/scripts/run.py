""" Estimate texture budgets and flag duplicate asset content. """
import json
import sys
from pathlib import Path


def analyze(data):
    seen, repeats = {}, []
    for t in data["textures"]:
        key = t["digest"] or t["name"]
        if key in seen:
            repeats.append(t["name"])
        else:
            seen[key] = 4 * t["width"] * t["height"]
    total = sum(seen.values()) / 1048576
    return dict(unique_mib=total, over_budget=total > data["budget_mib"], duplicates=repeats)


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
