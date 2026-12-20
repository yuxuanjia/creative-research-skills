""" Validate survey scales and reverse specified items. """
import json
import sys
from pathlib import Path


def analyze(data):
    lo, hi = data["low"], data["high"]
    if lo >= hi or not set(data["reverse"]) <= set(data["items"]):
        raise ValueError("Check scales and reverse keys")
    seen, output = set(), []
    for row in data["rows"]:
        flags = ["duplicate"] if row["id"] in seen else []
        seen.add(row["id"])
        values = {}
        for key in data["items"]:
            v = row.get(key)
            if type(v) not in (int, float) or not lo <= v <= hi:
                flags.append(key + (" missing" if v is None else " invalid"))
                values[key] = None
            else:
                values[key] = lo + hi - v if key in data["reverse"] else v
        output.append(dict(id=row["id"], values=values, flags=flags))
    return output


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
