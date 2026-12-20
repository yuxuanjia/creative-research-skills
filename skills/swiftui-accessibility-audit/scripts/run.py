""" Flag SwiftUI controls for manual accessibility testing. """
import json
import sys
from pathlib import Path
import re

def analyze(data):
    flags = []
    for number, line in enumerate(data["source"].splitlines(), 1):
        if "Image(systemName:" in line and ".accessibilityLabel" not in line:
            flags.append([number, "Check spoken label or decorative status"])
        if re.search(r"\.system\(\s*size:\s*\d", line):
            flags.append([number, "Check Dynamic Type scaling"])
    return flags


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
