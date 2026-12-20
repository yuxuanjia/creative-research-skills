""" Check denominators, rounded percentages and interval bounds. """
import json
import sys
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

def analyze(data):
    output = []
    for row in data:
        k, n = row["count"], row["total"]
        if n <= 0 or not 0 <= k <= n:
            output.append(dict(id=row["id"], invalid_count=True))
            continue
        pct = (Decimal(k)*100/Decimal(n)).quantize(Decimal(1).scaleb(-row["decimals"]), ROUND_HALF_UP)
        output.append(dict(id=row["id"], computed=str(pct),
                           mismatch=pct != Decimal(str(row["percent"])),
                           reversed_interval=row["lower"] > row["upper"]))
    return output


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
