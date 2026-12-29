#!/usr/bin/env python3
"""Deterministic 2D sprite sheet slicing, chroma-key peeling, atlas JSON, and contact sheet tool."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    Image = None  # type: ignore
    ImageDraw = None  # type: ignore


KEY_COLORS = {
    "magenta": (255, 0, 255),
    "green": (0, 255, 0),
}


def color_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def peel_chroma(img: "Image.Image", key_rgb: tuple[int, int, int], tolerance: float) -> "Image.Image":
    rgba = img.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            d = color_dist((r, g, b), key_rgb)
            if d <= tolerance:
                px[x, y] = (0, 0, 0, 0)
            elif d <= tolerance * 1.45:
                # Feather & mild despill on boundary pixels.
                alpha = int(a * (d - tolerance) / (tolerance * 0.45))
                if key_rgb == (255, 0, 255):
                    avg_rb = (r + b) // 2
                    r = min(r, g + (r - g) // 3) if r > g else r
                    b = min(b, g + (b - g) // 3) if b > g else b
                    _ = avg_rb
                elif key_rgb == (0, 255, 0):
                    g = min(g, max(r, b))
                px[x, y] = (r, g, b, max(0, min(255, alpha)))
    return rgba


def build_contact_sheet(frames: list["Image.Image"], cell_w: int, cell_h: int) -> "Image.Image":
    pad = 8
    sheet = Image.new("RGBA", (len(frames) * (cell_w + pad) + pad, cell_h + pad * 2), (24, 24, 28, 255))
    draw = ImageDraw.Draw(sheet)
    for idx, frame in enumerate(frames):
        ox = pad + idx * (cell_w + pad)
        oy = pad
        draw.rectangle([ox, oy, ox + cell_w - 1, oy + cell_h - 1], outline=(72, 72, 82, 255))
        sheet.alpha_composite(frame, (ox, oy))
    return sheet


def cmd_slice_and_peel(args: argparse.Namespace) -> int:
    src = Image.open(args.input).convert("RGBA")
    sw, sh = src.size
    if sw % args.cols != 0 or sh % args.rows != 0:
        print(f"ERROR: sheet size {sw}x{sh} not evenly divisible by {args.cols}x{args.rows}", file=sys.stderr)
        return 2
    cw, ch = sw // args.cols, sh // args.rows
    key_rgb = KEY_COLORS[args.key]

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames_meta = []
    frames_imgs = []
    idx = 0
    for r in range(args.rows):
        for c in range(args.cols):
            box = (c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)
            cell = peel_chroma(src.crop(box), key_rgb, args.tolerance)
            name = f"frame_{idx:02d}.png"
            cell.save(out_dir / name)
            frames_imgs.append(cell)
            frames_meta.append({"index": idx, "file": name, "x": box[0], "y": box[1], "w": cw, "h": ch, "pivot": [0.5, 1.0]})
            idx += 1

    contact = build_contact_sheet(frames_imgs, cw, ch)
    contact.save(out_dir / "contact_sheet.png")
    atlas = {"source": Path(args.input).name, "cellW": cw, "cellH": ch, "cols": args.cols, "rows": args.rows, "key": args.key, "frames": frames_meta}
    (out_dir / "atlas.json").write_text(json.dumps(atlas, indent=2) + "\n", encoding="utf-8")
    print(f"OK: sliced {len(frames_imgs)} frames ({cw}x{ch}) with chroma peel '{args.key}' -> {out_dir}")
    return 0


def main() -> int:
    if Image is None:
        print("ERROR: Pillow is required. Install with: pip install pillow", file=sys.stderr)
        return 2
    parser = argparse.ArgumentParser(description="2D sprite slicing and chroma-key peeling tool.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("slice-and-peel", help="Slice grid sheet, peel chroma background, emit atlas.json & contact_sheet.png")
    sp.add_argument("input", help="Input sprite sheet PNG")
    sp.add_argument("--cols", type=int, required=True)
    sp.add_argument("--rows", type=int, default=1)
    sp.add_argument("--key", choices=tuple(KEY_COLORS), default="magenta")
    sp.add_argument("--tolerance", type=float, default=65.0)
    sp.add_argument("--out", required=True)
    sp.set_defaults(func=cmd_slice_and_peel)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
