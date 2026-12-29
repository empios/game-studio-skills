#!/usr/bin/env python3
"""Generate deterministic per-cell 2D tangent-space normal maps (OpenGL +Y or DirectX -Y)."""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore

SQRT2 = 1.4142135623730951


def chamfer_distance(mask: list[list[bool]]) -> list[list[float]]:
    h = len(mask)
    w = len(mask[0]) if h else 0
    inf = 1e6
    dist = [[inf if mask[y][x] else 0.0 for x in range(w)] for y in range(h)]

    for y in range(h):
        row = dist[y]
        for x in range(w):
            if row[x] == 0.0:
                continue
            d = row[x]
            if x > 0 and row[x - 1] + 1.0 < d:
                d = row[x - 1] + 1.0
            if y > 0:
                prev = dist[y - 1]
                if prev[x] + 1.0 < d:
                    d = prev[x] + 1.0
                if x > 0 and prev[x - 1] + SQRT2 < d:
                    d = prev[x - 1] + SQRT2
                if x + 1 < w and prev[x + 1] + SQRT2 < d:
                    d = prev[x + 1] + SQRT2
            row[x] = d

    for y in range(h - 1, -1, -1):
        row = dist[y]
        for x in range(w - 1, -1, -1):
            if row[x] == 0.0:
                continue
            d = row[x]
            if x + 1 < w and row[x + 1] + 1.0 < d:
                d = row[x + 1] + 1.0
            if y + 1 < h:
                nxt = dist[y + 1]
                if nxt[x] + 1.0 < d:
                    d = nxt[x] + 1.0
                if x + 1 < w and nxt[x + 1] + SQRT2 < d:
                    d = nxt[x + 1] + SQRT2
                if x > 0 and nxt[x - 1] + SQRT2 < d:
                    d = nxt[x - 1] + SQRT2
            row[x] = d

    return dist


def cell_to_normals(
    cell: "Image.Image",
    bevel_radius: float,
    relief_weight: float,
    strength: float,
    max_tilt_deg: float,
    alpha_threshold: int,
    directx_y: bool,
) -> "Image.Image":
    w, h = cell.size
    px = cell.load()
    mask = [[px[x, y][3] >= alpha_threshold for x in range(w)] for y in range(h)]
    dist = chamfer_distance(mask)

    luma = [[0.0] * w for _ in range(h)]
    height = [[0.0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
            luma[y][x] = lum
            if mask[y][x]:
                hd = min(dist[y][x] / max(0.5, bevel_radius), 1.0)
                # Circular dome bevel rising smoothly from silhouette edge toward interior.
                dome = math.sqrt(max(0.0, 1.0 - (1.0 - hd) ** 2))
                height[y][x] = dome
            else:
                height[y][x] = 0.0

    def sample_h(x: int, y: int) -> float:
        cx = max(0, min(w - 1, x))
        cy = max(0, min(h - 1, y))
        return height[cy][cx]

    def sample_l(x: int, y: int) -> float:
        cx = max(0, min(w - 1, x))
        cy = max(0, min(h - 1, y))
        if not mask[cy][cx]:
            return luma[max(0, min(h - 1, y))][max(0, min(w - 1, x))]
        return luma[cy][cx]

    max_xy = math.tan(math.radians(max(1.0, min(85.0, max_tilt_deg))))
    out = Image.new("RGBA", (w, h), (128, 128, 255, 0))
    opx = out.load()

    for y in range(h):
        for x in range(w):
            if not mask[y][x]:
                continue
            # Central-difference gradient strictly clamped within the current cell (zero bleed).
            gx_d = (sample_h(x + 1, y) - sample_h(x - 1, y)) * 0.5
            gy_d = (sample_h(x, y + 1) - sample_h(x, y - 1)) * 0.5

            # 3x3 Sobel luminance relief inside the opaque region.
            if relief_weight > 0.0:
                l00 = sample_l(x - 1, y - 1) if (0 <= x - 1 < w and 0 <= y - 1 < h and mask[y - 1][x - 1]) else luma[y][x]
                l10 = sample_l(x, y - 1) if (0 <= y - 1 < h and mask[y - 1][x]) else luma[y][x]
                l20 = sample_l(x + 1, y - 1) if (0 <= x + 1 < w and 0 <= y - 1 < h and mask[y - 1][x + 1]) else luma[y][x]
                l01 = sample_l(x - 1, y) if (0 <= x - 1 < w and mask[y][x - 1]) else luma[y][x]
                l21 = sample_l(x + 1, y) if (0 <= x + 1 < w and mask[y][x + 1]) else luma[y][x]
                l02 = sample_l(x - 1, y + 1) if (0 <= x - 1 < w and 0 <= y + 1 < h and mask[y + 1][x - 1]) else luma[y][x]
                l12 = sample_l(x, y + 1) if (0 <= y + 1 < h and mask[y + 1][x]) else luma[y][x]
                l22 = sample_l(x + 1, y + 1) if (0 <= x + 1 < w and 0 <= y + 1 < h and mask[y + 1][x + 1]) else luma[y][x]
                gx_l = ((l20 + 2.0 * l21 + l22) - (l00 + 2.0 * l01 + l02)) * 0.25
                gy_l = ((l02 + 2.0 * l12 + l22) - (l00 + 2.0 * l10 + l20)) * 0.25
            else:
                gx_l = 0.0
                gy_l = 0.0

            dhdx = (gx_d + relief_weight * gx_l) * strength
            dhdy_screen = (gy_d + relief_weight * gy_l) * strength

            # OpenGL (+Y up): N = (-dh/dx, +dh/dy_screen, 1). DirectX (-Y up): flip Y.
            nx = -dhdx
            ny = -dhdy_screen if directx_y else dhdy_screen
            mag_xy = math.hypot(nx, ny)
            if mag_xy > max_xy:
                scale = max_xy / mag_xy
                nx *= scale
                ny *= scale
            nz = 1.0
            inv_len = 1.0 / math.sqrt(nx * nx + ny * ny + nz * nz)
            nx *= inv_len
            ny *= inv_len
            nz *= inv_len

            r = max(0, min(255, int(round((nx * 0.5 + 0.5) * 255.0))))
            g = max(0, min(255, int(round((ny * 0.5 + 0.5) * 255.0))))
            b = max(0, min(255, int(round((nz * 0.5 + 0.5) * 255.0))))
            opx[x, y] = (r, g, b, px[x, y][3])

    return out


def main() -> int:
    if Image is None:
        print("ERROR: Pillow is required. Install with: pip install pillow", file=sys.stderr)
        return 2

    parser = argparse.ArgumentParser(
        description="Generate per-cell 2D tangent-space normal maps from a sprite or sprite sheet."
    )
    parser.add_argument("input", help="Input RGBA sprite or sheet PNG/WebP")
    parser.add_argument("--out", required=True, help="Output normal-map PNG path")
    parser.add_argument("--cols", type=int, default=1, help="Grid columns (per-cell isolation)")
    parser.add_argument("--rows", type=int, default=1, help="Grid rows (per-cell isolation)")
    parser.add_argument("--bevel-radius", type=float, default=6.0, help="Silhouette dome radius in pixels")
    parser.add_argument("--relief-weight", type=float, default=0.6, help="Luminance Sobel relief blend weight")
    parser.add_argument("--strength", type=float, default=2.2, help="Normal gradient multiplier")
    parser.add_argument("--max-tilt-deg", type=float, default=45.0, help="Max tilt angle from Z axis (e.g. 30 for pixel art)")
    parser.add_argument("--alpha-threshold", type=int, default=128)
    parser.add_argument("--convention", choices=("opengl", "directx"), default="opengl")
    args = parser.parse_args()

    src = Image.open(args.input).convert("RGBA")
    sw, sh = src.size
    if sw % args.cols != 0 or sh % args.rows != 0:
        print(f"ERROR: image size {sw}x{sh} not evenly divisible by {args.cols}x{args.rows}", file=sys.stderr)
        return 2

    cw, ch = sw // args.cols, sh // args.rows
    out_sheet = Image.new("RGBA", (sw, sh), (128, 128, 255, 0))
    directx_y = args.convention == "directx"

    for r in range(args.rows):
        for c in range(args.cols):
            box = (c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)
            normal_cell = cell_to_normals(
                src.crop(box),
                bevel_radius=args.bevel_radius,
                relief_weight=args.relief_weight,
                strength=args.strength,
                max_tilt_deg=args.max_tilt_deg,
                alpha_threshold=args.alpha_threshold,
                directx_y=directx_y,
            )
            out_sheet.paste(normal_cell, (box[0], box[1]))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_sheet.save(out_path)
    print(
        f"OK: generated {sw}x{sh} tangent-space normal map "
        f"({args.cols}x{args.rows} cells, {args.convention}, max_tilt={args.max_tilt_deg:.0f}deg) -> {out_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
