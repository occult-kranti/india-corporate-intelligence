#!/usr/bin/env python3
"""Check that archive additions preserve every recorded baseline file."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = ROOT / "docs/olympus/archive/2026-11-25/baseline-file-inventory.json"


def main() -> int:
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    failures = []
    total_bytes = 0
    for entry in baseline["files"]:
        path = ROOT / entry["path"]
        if not path.is_file():
            failures.append({"path": entry["path"], "reason": "missing"})
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        size = path.stat().st_size
        total_bytes += size
        if actual != entry["sha256"] or size != entry["bytes"]:
            failures.append({"path": entry["path"], "reason": "bytes_changed"})
    print(json.dumps({
        "valid": not failures,
        "baseline_commit": baseline["baseline_commit"],
        "files_checked": len(baseline["files"]),
        "bytes_checked": total_bytes,
        "failures": failures,
        "scope": "Existing tracked bytes only; not application execution, source truth or live deployment.",
    }, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
