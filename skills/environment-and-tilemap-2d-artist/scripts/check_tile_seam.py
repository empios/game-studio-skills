#!/usr/bin/env python3
"""Check horizontal and vertical wrap seams for tileable 2D textures/tiles (optional Pillow 3x3 preview)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore


def avg_edge_diff(pixels_a: list[tuple[int, int, int]], pixels_b: list[tuple[int, int, int]]) -> float:
    total = 0.0
    for a, b in zip(pixels_a, pixels_b):
        total += (abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])) / 3.0
    return total / max(1, len(pixels_a))


def main() -> int:
    if Image is None:
        print("ERROR: Pillow is required. Install with: pip install pillow", file=sys.stderr)
        return 2
    parser = argparse.ArgumentParser(description="Verify seamless wrap edges of a 2D tile image.")
    parser.add_argument("tile_image", help="Path to tile image (PNG/WebP)")
    parser.add_argument("--max-diff", type=float, default=18.0, help="Max mean RGB channel delta across opposite edges")
    parser.add_argument("--axis", choices=("both", "x", "y"), default="both")
    parser.add_argument("--grid-out", default=None, help="Optional output path for 3x3 tiled preview PNG")
    args = parser.parse_args()

    img = Image.open(args.tile_image).convert("RGB")
    w, h = img.size
    left = [img.getpixel((0, y)) for y in range(h)]
    right = [img.getpixel((w - 1, y)) for y in range(h)]
    top = [img.getpixel((x, 0)) for x in range(w)]
    bottom = [img.getpixel((x, h - 1)) for x in range(w)]

    dx = avg_edge_diff(left, right)
    dy = avg_edge_diff(top, bottom)

    issues: list[str] = []
    if args.axis in ("both", "x") and dx > args.max_diff:
        issues.append(f"horizontal seam too sharp ({dx:.2f} > {args.max_diff:.2f})")
    if args.axis in ("both", "y") and dy > args.max_diff:
        issues.append(f"vertical seam too sharp ({dy:.2f} > {args.max_diff:.2f})")

    if args.grid_out:
        grid = Image.new("RGB", (w * 3, h * 3))
        for gy in range(3):
            for gx in range(3):
                grid.paste(img, (gx * w, gy * h))
        out_path = Path(args.grid_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        grid.save(out_path)

    status = "FAIL" if issues else "PASS"
    print(f"[{status}] {Path(args.tile_image).name}  size={w}x{h}  seam_x={dx:.2f}  seam_y={dy:.2f}  (max {args.max_diff:.2f})")
    for msg in issues:
        print(f"  - {msg}", file=sys.stderr)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
