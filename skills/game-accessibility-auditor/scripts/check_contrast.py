#!/usr/bin/env python3
"""Check WCAG contrast ratios for foreground/background color pairs in JSON (stdlib only)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def hex_to_rgb(value: str) -> tuple[float, float, float]:
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"invalid hex color: {value!r}")
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def linearize(c: float) -> float:
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    r, g, b = hex_to_rgb(hex_color)
    return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit WCAG contrast ratios from a JSON palette file.")
    parser.add_argument("palette_json", help="JSON file with {'pairs': [{'name','fg','bg','min'}]}")
    args = parser.parse_args()

    data = json.loads(Path(args.palette_json).read_text(encoding="utf-8"))
    pairs = data.get("pairs", [])
    if not pairs:
        print("ERROR: palette JSON has no 'pairs' list", file=sys.stderr)
        return 2

    failed = 0
    for item in pairs:
        name = item["name"]
        fg, bg = item["fg"], item["bg"]
        threshold = float(item.get("min", 4.5))
        ratio = contrast_ratio(fg, bg)
        ok = ratio >= threshold
        status = "PASS" if ok else "FAIL"
        if not ok:
            failed += 1
        print(f"[{status}] {name:<24} {fg} on {bg}  ratio={ratio:.2f}:1 (min {threshold:.1f}:1)")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
