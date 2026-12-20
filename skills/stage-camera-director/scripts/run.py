""" Plan camera moves and measure travel speed between stage marks. """
import json
import sys
from pathlib import Path
import math

def analyze(data):
    moves = []
    for a, b in zip(data["marks"], data["marks"][1:]):
        seconds = b["second"] - a["second"]
        if seconds <= 0 or any(len(m["xyz"]) != 3 for m in [a, b]):
            raise ValueError("Expected increasing times and three coordinates")
        speed = math.dist(a["xyz"], b["xyz"]) / seconds
        moves.append(dict(start=a["second"], speed_m_s=speed, review=speed > data["limit"]))
    return moves


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
