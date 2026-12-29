#!/usr/bin/env python3
"""Validate EN/PL localization JSON pairs: missing keys, placeholders, length caps, and humanized gate."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"\{[A-Za-z0-9_]+\}")


def unpack(val):
    if isinstance(val, str):
        return val, None, False
    return str(val.get("text", "")), val.get("maxLen"), bool(val.get("humanized", False))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EN and PL i18n JSON files.")
    parser.add_argument("en_json", help="Source/reference EN JSON file")
    parser.add_argument("pl_json", help="Target PL JSON file (must pass humanizer-polish)")
    parser.add_argument("--allow-unhumanized", action="store_true", help="Warn instead of fail for draft runs")
    parser.add_argument("--require-en-humanized", action="store_true", help="Also require humanized: true on EN entries (english-editor-humanizer)")
    args = parser.parse_args()

    en = json.loads(Path(args.en_json).read_text(encoding="utf-8"))
    pl = json.loads(Path(args.pl_json).read_text(encoding="utf-8"))

    errors: list[str] = []
    warnings: list[str] = []
    for key in sorted(en):
        if key not in pl:
            errors.append(f"MISSING key in PL: {key}")
            continue
        en_text, en_max, en_humanized = unpack(en[key])
        pl_text, pl_max, humanized = unpack(pl[key])
        if set(PLACEHOLDER_RE.findall(en_text)) != set(PLACEHOLDER_RE.findall(pl_text)):
            errors.append(f"PLACEHOLDER mismatch in '{key}': EN={PLACEHOLDER_RE.findall(en_text)} PL={PLACEHOLDER_RE.findall(pl_text)}")
        cap = pl_max if pl_max is not None else en_max
        if cap is not None and len(pl_text) > int(cap):
            errors.append(f"LENGTH overflow in '{key}': {len(pl_text)} > maxLen {cap}")
        if args.require_en_humanized and not en_humanized:
            msg = f"UNHUMANIZED EN key '{key}' (must run english-editor-humanizer)"
            if args.allow_unhumanized:
                warnings.append(msg)
            else:
                errors.append(msg)
        if not humanized:
            msg = f"UNHUMANIZED PL key '{key}' (must run polish-editor-humanizer)"
            if args.allow_unhumanized:
                warnings.append(msg)
            else:
                errors.append(msg)

    extra = sorted(set(pl) - set(en))
    for key in extra:
        warnings.append(f"EXTRA key in PL not in EN: {key}")

    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)
    if errors:
        print(f"I18N CHECK FAILED ({len(errors)} errors):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    gate_label = "EN+PL humanized gates" if args.require_en_humanized else "PL humanized gate"
    print(f"OK: validated {len(en)} i18n keys (all placeholders, lengths, and {gate_label} PASS).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
