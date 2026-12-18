---
name: research-reproducibility
description: "Record file hashes, the execution environment and differences between runs. Use for research reproducibility."
---

Identify the target result, code revision, data version, environment, seed and tolerance before rerunning. Select individual input paths under the working root for the manifest. Exclude credentials and confidential files. Keep manifests local until filenames are reviewed.

Review commands before executing them. Use an isolated output folder and preserve the original results. Compare deterministic artifacts by hash and numeric results by the agreed tolerance. Record exact commands, tool versions, missing dependencies and mismatches. Distinguish inspection only, attempted rerun and successful replication.

The example hashes two local files with SHA-256. Matching hashes establish file identity only.

    python3 scripts/manifest.py SKILL.md README.md > hashes.json
