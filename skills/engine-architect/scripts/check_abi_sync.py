#!/usr/bin/env python3
"""Verify numeric ABI/snapshot constants match across engine and host source files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def check_file(path: Path, constants: dict[str, int]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []
    for name, expected in constants.items():
        # Match common declarations: `const OFF_HP = 4`, `OFF_HP: u32 = 4`, `OFF_HP = 4,`, `"OFF_HP": 4`
        pat = re.compile(rf"(?:const\s+|pub\s+const\s+|\b|\"){re.escape(name)}(?:\"|)\s*(?::\s*[A-Za-z0-9_]+)?\s*[=:]\s*(-?\d+)")
        matches = pat.findall(text)
        if not matches:
            issues.append(f"{path}: missing constant {name} (expected {expected})")
            continue
        actual_vals = [int(m) for m in matches]
        if any(v != expected for v in actual_vals):
            issues.append(f"{path}: mismatch for {name}: found {actual_vals}, expected {expected}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ABI offset parity across engine & host files.")
    parser.add_argument("spec_json", help="JSON with {'files': [...], 'constants': {'NAME': int}}")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    files = [Path(f) for f in spec.get("files", [])]
    constants = {k: int(v) for k, v in spec.get("constants", {}).items()}
    if not files or not constants:
        print("ERROR: spec must define non-empty 'files' and 'constants'", file=sys.stderr)
        return 2

    errors: list[str] = []
    for f in files:
        if not f.exists():
            errors.append(f"missing file: {f}")
            continue
        errors.extend(check_file(f, constants))

    if errors:
        print(f"ABI SYNC FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"OK: {len(constants)} ABI constants synchronized across {len(files)} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
