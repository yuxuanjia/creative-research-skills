"""Compare digitized data to a known sampling grid. Python 3.9+."""
import argparse
import csv
import json
import math
from statistics import mean


def read(path, column):
    data = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"x", column} <= set(reader.fieldnames or []):
            raise ValueError(f"Expected x and {column} columns")
        for row in reader:
            x = float(row["x"])
            if not math.isfinite(x) or x in data:
                raise ValueError(f"Invalid or duplicate x at line {reader.line_num}")
            value = row[column]
            y = float(value) if value and value.strip() else None
            if y is not None and not math.isfinite(y):
                raise ValueError(f"Nonfinite value at line {reader.line_num}")
            data[x] = y
    if not data:
        raise ValueError("Empty dataset")
    return data


def audit(values, reference=None):
    grid = sorted(reference if reference is not None else values)
    observed = [x for x in grid if values.get(x) is not None]
    gaps = []
    run = 0
    for x in grid:
        if values.get(x) is None:
            if not run:
                gaps.append([x, x, 0])
            run += 1
            gaps[-1][1:] = [x, run]
        else:
            run = 0
    result = dict(grid="reference" if reference else "input rows", total=len(grid),
                  recovered=len(observed), missing_runs=gaps,
                  extra_x=sorted(set(values).difference(grid)))
    if reference is not None:
        if None in reference.values():
            raise ValueError("Reference contains missing values")
        errors = [abs(values[x] - reference[x]) for x in observed]
        result.update(mae=mean(errors) if errors else None,
                      max_error=max(errors, default=None))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--reference")
    args = parser.parse_args()
    try:
        report = audit(read(args.csv, "recovered_y"),
                       read(args.reference, "y") if args.reference else None)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
