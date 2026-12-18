---
name: chart-data-audit
description: Audit recovered chart data for gaps, off-grid samples and reconstruction errors against optional ground truth. Use after digitization or when reviewing a CSV for a paper.
---

Identify the series, axis units, scale and expected x grid. Keep source files intact. Split multiple series before checking, and document any unit conversions. Inspect the original chart if available for log scales, truncated axes and legend overlap.

Run from this skill folder with Python 3.9+. Prepare UTF-8 CSV columns x,recovered_y and optional x,y for a known reference. Blank recovered values represent missing observations.

    python3 scripts/audit.py sample.csv --reference truth.csv

Match x exactly. Report off-grid values separately. Each missing run gives first x, last x and count on the sorted grid. If no reference is supplied, the denominator counts only rows present in the input. Do not infer dropped rows or accuracy from that number.

Report recovered/expected, missing intervals, mean and maximum absolute errors with units, and any unresolved axis concerns. Compute errors only for matched observations. If no points match, describe accuracy as unknown. Keep gaps visible in any replot.

Example: a curve with 450 matched points out of 501 and a blank interval from x=4 to 5 may have low measured error. Report the 51 missing samples beside the error before advising reuse.
