""" Map changed paths to regression tests and uncovered files. """
import json
import sys
from pathlib import Path
from fnmatch import fnmatchcase

def analyze(data):
    tests, missing = set(), []
    for path in data["paths"]:
        hits = {test for pattern, names in data["rules"].items()
                if fnmatchcase(path, pattern) for test in names}
        tests.update(hits)
        if not hits:
            missing.append(path)
    return dict(planned=sorted(tests), unmapped=missing)


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
