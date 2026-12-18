"""Hash explicitly selected local files without executing project code."""
import hashlib
import json
from pathlib import Path
import sys


def manifest(root, paths):
    root = Path(root).resolve()
    result = {}
    for name in paths:
        path = (root / name).resolve(strict=True)
        key = path.relative_to(root).as_posix()
        if not path.is_file():
            raise ValueError("Select individual files")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        result[key] = digest.hexdigest()
    if not result:
        raise ValueError("Select at least one file")
    return result


if __name__ == "__main__":
    print(json.dumps(manifest(Path.cwd(), sys.argv[1:]), sort_keys=True, indent=2))
