""" Merge lighting, sound and scenery cues into a running order. """
import json
import sys
from pathlib import Path


def analyze(data):
    events, seen = [], set()
    for cue in data:
        if cue["id"] in seen or cue["lead"] < 0:
            raise ValueError("Duplicate cue or negative lead")
        seen.add(cue["id"])
        for action, offset in [("STANDBY", cue["lead"]), ("GO", 0)]:
            events.append(dict(cue, action=action, second=cue["go"] - offset))
    return sorted(events, key=lambda e: (e["second"], e["action"] == "GO"))


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
