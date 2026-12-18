"""Review a local iOS release evidence manifest. Python 3.9+."""
import json
import sys
from pathlib import Path


def review(data):
    issues = []
    app = data["app"]
    for key in ("version", "build"):
        if not str(app.get(key) or "").strip():
            issues.append(f"app.{key} missing")
    for i, ext in enumerate(data.get("extensions", [])):
        for key in ("version", "build"):
            if str(ext.get(key)) != str(app.get(key)):
                issues.append(f"extensions[{i}].{key} differs from app")
    if not data.get("locales"):
        issues.append("no store listings supplied")
    for locale, listing in data.get("locales", {}).items():
        for field in ("name", "description", "support", "privacy"):
            text = str(listing.get(field) or "").strip()
            if not text or any(tag in text.upper() for tag in ("TODO", "TBD", "待补")):
                issues.append(f"{locale}.{field} incomplete")
        for i, claim in enumerate(listing.get("claims", [])):
            if not str(claim.get("evidence") or "").strip():
                issues.append(f"{locale}.claims[{i}] missing evidence")
    return issues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/review.py manifest.json")
    try:
        issues = review(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as exc:
        sys.exit(f"Invalid release manifest: {exc}")
    print(json.dumps({"review_items": issues}, indent=2, ensure_ascii=False))
    sys.exit(1 if issues else 0)
