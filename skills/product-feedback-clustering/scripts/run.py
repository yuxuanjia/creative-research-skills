""" Group similar feedback with character bigram overlap. """
import json
import sys
from pathlib import Path


def analyze(data):
    def features(s):
        s = "".join(c for c in s.casefold() if c.isalnum())
        return set(zip(s, s[1:])) or set(s)
    rows = list(map(features, data["texts"]))
    threshold = data["threshold"]
    if not 0 < threshold <= 1:
        raise ValueError("Threshold must be in (0, 1]")
    groups = []
    for i, a in enumerate(rows):
        near = {j for j, b in enumerate(rows[:i]) if a and len(a & b)/len(a | b) >= threshold}
        merged = {i}
        for g in groups[:]:
            if g & near:
                merged |= g
                groups.remove(g)
        groups.append(merged)
    return [[i+1 for i in sorted(g)] for g in groups]


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
