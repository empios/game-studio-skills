#!/usr/bin/env python3
"""Verify every asset file under a directory is tracked in provenance-ledger.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ("path", "tool", "aiCategory", "humanWork", "license")
VALID_AI = {"none", "pre-generated", "live-generated"}
IGNORE_EXTS = {".json", ".md", ".txt", ".license"}
RISK_TOKENS = ("agpl", "non-commercial", "nc-", "unknown", "no license")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit asset directory against provenance-ledger.json")
    parser.add_argument("assets_dir", help="Path to asset directory (e.g. web/assets)")
    parser.add_argument("ledger_json", help="Path to provenance-ledger.json")
    args = parser.parse_args()

    assets_dir = Path(args.assets_dir).resolve()
    ledger = json.loads(Path(args.ledger_json).read_text(encoding="utf-8"))
    entries = ledger.get("assets", [])

    errors: list[str] = []
    tracked: dict[str, dict] = {}
    for idx, entry in enumerate(entries):
        for field in REQUIRED_FIELDS:
            if not entry.get(field):
                errors.append(f"entry[{idx}] missing required field '{field}'")
        ai_cat = str(entry.get("aiCategory", ""))
        if ai_cat not in VALID_AI:
            errors.append(f"entry[{idx}] invalid aiCategory {ai_cat!r} (expected {sorted(VALID_AI)})")
        lic = str(entry.get("license", "")).lower()
        if any(tok in lic for tok in RISK_TOKENS):
            errors.append(f"entry[{idx}] license risk flag for {entry.get('path')}: {entry.get('license')!r}")
        if entry.get("path"):
            tracked[Path(entry["path"]).as_posix()] = entry

    on_disk = [
        p.relative_to(assets_dir).as_posix()
        for p in sorted(assets_dir.rglob("*"))
        if p.is_file() and p.suffix.lower() not in IGNORE_EXTS
    ]
    for rel in on_disk:
        if rel not in tracked:
            errors.append(f"UNTRACKED asset on disk: {rel}")

    if errors:
        print(f"PROVENANCE AUDIT FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    ai_count = sum(1 for e in entries if e.get("aiCategory") != "none")
    print(f"OK: {len(on_disk)} files tracked, {len(entries)} ledger entries ({ai_count} AI-assisted), 0 issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
