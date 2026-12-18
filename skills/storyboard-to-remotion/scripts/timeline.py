"""Convert shot durations to consecutive Remotion frame ranges."""
import csv
from fractions import Fraction
import json
import sys


def timeline(rows, fps):
    if fps <= 0:
        raise ValueError("FPS must be positive")
    elapsed, start, shots = Fraction(0), 0, []
    for row in rows:
        elapsed += Fraction(row["seconds"])
        end = round(elapsed * fps)
        if end <= start or not row["title"].strip():
            raise ValueError("Each named shot needs at least one frame")
        shots.append(dict(title=row["title"], start=start, frames=end-start))
        start = end
    if not shots:
        raise ValueError("Empty storyboard")
    return dict(fps=fps, durationInFrames=start, shots=shots)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        print(json.dumps(timeline(csv.DictReader(f), int(sys.argv[2])), ensure_ascii=False, indent=2))
