""" Summarize frame times and count missed frame budgets. """
import json
import sys
from pathlib import Path
import math
from statistics import median

def analyze(data):
    times = sorted(data["ms"])
    if not times or data["hz"] <= 0 or times[0] < 0:
        raise ValueError("Expected nonnegative frame times and positive refresh rate")
    budget = 1000 / data["hz"]
    return dict(median=median(times), p95=times[math.ceil(.95*len(times))-1],
                budget_ms=budget, over_budget=sum(t > budget for t in times))


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
