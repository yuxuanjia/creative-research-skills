"""Validate proposed cue timing per lighting group."""
import csv
import math
import sys


def check(rows):
    ends = {}
    seen = set()
    for row in rows:
        cue, group = row["cue"].strip(), row["group"].strip()
        t, fade, level = (float(row[k]) for k in ("start_s", "fade_s", "level_pct"))
        if not cue or not group or (cue, group) in seen:
            raise ValueError("Missing or repeated cue/group")
        if not all(math.isfinite(v) for v in (t, fade, level)) or min(t, fade) < 0 or not 0 <= level <= 100:
            raise ValueError(f"{cue}: invalid time or level")
        if t < ends.get(group, 0):
            yield f"{cue}: review overlapping fades or row order for {group}"
        ends[group] = max(ends.get(group, 0), t + fade)
        seen.add((cue, group))
    if not seen:
        raise ValueError("No cues")


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        issues = list(check(csv.DictReader(f)))
    print("\n".join(issues) or "No overlapping fades detected")
    sys.exit(bool(issues))
