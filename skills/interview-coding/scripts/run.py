""" Redact listed identifiers and suggest qualitative codes. """
import json
import sys
from pathlib import Path
import re

def analyze(data):
    output = []
    for i, text in enumerate(data["excerpts"], 1):
        for word in sorted(filter(None, data["redact"]), key=len, reverse=True):
            text = re.sub(re.escape(word), "[redacted]", text, flags=re.I)
        codes = [k for k, terms in data["codes"].items()
                 if any(term.casefold() in text.casefold() for term in terms)]
        output.append(dict(id=i, excerpt=text, candidates=codes))
    return output


if __name__ == "__main__":
    path = Path(sys.argv[1])
    print(json.dumps(analyze(json.loads(path.read_text(encoding="utf-8-sig"))), ensure_ascii=False, indent=2, allow_nan=False))
