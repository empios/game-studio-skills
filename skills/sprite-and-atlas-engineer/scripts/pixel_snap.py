#!/usr/bin/env python3
"""Deterministic pixel-art anti-mixel snapper, orphan cleanup, and OKLab palette snap."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore


def parse_hex(value: str) -> tuple[int, int, int]:
    h = value.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected #RRGGBB color, got {value!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def srgb_to_linear(channel: int) -> float:
    c = channel / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rgb_to_oklab(rgb: tuple[int, int, int]) -> tuple[float, float, float]:
    r, g, b = srgb_to_linear(rgb[0]), srgb_to_linear(rgb[1]), srgb_to_linear(rgb[2])
    l_ = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1.0 / 3.0)
    m_ = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1.0 / 3.0)
    s_ = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1.0 / 3.0)
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def load_palette(path: Path) -> list[tuple[int, int, int]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    colors: list[tuple[int, int, int]] = []
    if isinstance(data, list):
        colors.extend(parse_hex(c) for c in data)
    elif isinstance(data, dict):
        if "outline" in data and data["outline"]:
            colors.append(parse_hex(data["outline"]))
        for c in data.get("colors", []):
            colors.append(parse_hex(c))
        for ramp in data.get("ramps", {}).values():
            colors.extend(parse_hex(c) for c in ramp)
    else:
        raise ValueError("palette JSON must be a list of hex strings or an object with colors/ramps")
    # Preserve order while deduplicating.
    seen: set[tuple[int, int, int]] = set()
    uniq: list[tuple[int, int, int]] = []
    for c in colors:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    if not uniq:
        raise ValueError(f"no colors found in palette {path}")
    return uniq


def rgb_diff(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> int:
    if a[3] < 128 and b[3] < 128:
        return 0
    if (a[3] < 128) != (b[3] < 128):
        return 765
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def detect_pixel_size(img: "Image.Image", max_scale: int = 16) -> int:
    """Estimate logical pixel block size from edge-transition run lengths (fallback 1)."""
    px = img.load()
    w, h = img.size
    runs: Counter[int] = Counter()

    def scan_line(coords: list[tuple[int, int]]) -> None:
        if len(coords) < 2:
            return
        run = 1
        prev = px[coords[0]]
        for c in coords[1:]:
            cur = px[c]
            if rgb_diff(cur, prev) <= 18:
                run += 1
            else:
                if 2 <= run <= max_scale * 4:
                    runs[run] += 1
                run = 1
                prev = cur
        if 2 <= run <= max_scale * 4:
            runs[run] += 1

    step_y = max(1, h // 64)
    for y in range(0, h, step_y):
        scan_line([(x, y) for x in range(w)])
    step_x = max(1, w // 64)
    for x in range(0, w, step_x):
        scan_line([(x, y) for y in range(h)])

    if not runs:
        return 1

    best_scale = 1
    best_score = 0.0
    for s in range(2, min(max_scale, max(w, h)) + 1):
        if w < s * 2 and h < s * 2:
            continue
        score = sum(cnt for length, cnt in runs.items() if length % s == 0)
        total = sum(runs.values())
        ratio = score / max(1, total)
        # Prefer larger scale when nearly all transitions land on multiples of s.
        if ratio >= 0.72 and (ratio * 0.6 + (s / max_scale) * 0.4) > best_score:
            best_score = ratio * 0.6 + (s / max_scale) * 0.4
            best_scale = s
    return best_scale


def detect_offset(img: "Image.Image", scale: int) -> tuple[int, int]:
    """Pick grid phase (ox, oy) maximizing transitions aligned to grid lines."""
    if scale <= 1:
        return 0, 0
    px = img.load()
    w, h = img.size

    def score_x(ox: int) -> int:
        hits = 0
        for x in range(ox, w - 1, scale):
            for y in range(0, h, max(1, h // 64)):
                if rgb_diff(px[x, y], px[x + 1, y]) > 24:
                    hits += 1
        return hits

    def score_y(oy: int) -> int:
        hits = 0
        for y in range(oy, h - 1, scale):
            for x in range(0, w, max(1, w // 64)):
                if rgb_diff(px[x, y], px[x, y + 1]) > 24:
                    hits += 1
        return hits

    best_ox = (max(range(scale), key=score_x) + 1) % scale
    best_oy = (max(range(scale), key=score_y) + 1) % scale
    return best_ox, best_oy


def snap_to_grid(
    img: "Image.Image", scale: int, ox: int, oy: int, alpha_threshold: int
) -> "Image.Image":
    px = img.load()
    w, h = img.size
    out_w = max(1, (w - ox) // scale) if scale > 1 else w
    out_h = max(1, (h - oy) // scale) if scale > 1 else h
    out = Image.new("RGBA", (out_w, out_h), (0, 0, 0, 0))
    opx = out.load()

    for gy in range(out_h):
        for gx in range(out_w):
            x0 = ox + gx * scale
            y0 = oy + gy * scale
            opaque_colors: Counter[tuple[int, int, int]] = Counter()
            opaque_count = 0
            total = 0
            for yy in range(y0, min(h, y0 + scale)):
                for xx in range(x0, min(w, x0 + scale)):
                    r, g, b, a = px[xx, yy]
                    total += 1
                    if a >= alpha_threshold:
                        opaque_count += 1
                        opaque_colors[(r, g, b)] += 1
            if total > 0 and opaque_count * 2 >= total and opaque_colors:
                dom_rgb = opaque_colors.most_common(1)[0][0]
                opx[gx, gy] = (dom_rgb[0], dom_rgb[1], dom_rgb[2], 255)
            else:
                opx[gx, gy] = (0, 0, 0, 0)
    return out


def remove_cardinal_orphans(img: "Image.Image") -> tuple["Image.Image", int]:
    """Deterministic powder/unfaker pass: absorb isolated pixels matching all 4 neighbors."""
    w, h = img.size
    src = img.copy()
    spx = src.load()
    dpx = img.load()
    fixed = 0
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            cur = spx[x, y]
            if cur[3] == 0:
                continue
            neighbors = (spx[x - 1, y], spx[x + 1, y], spx[x, y - 1], spx[x, y + 1])
            if neighbors[0][3] > 0 and all(n == neighbors[0] for n in neighbors[1:]) and cur != neighbors[0]:
                dpx[x, y] = neighbors[0]
                fixed += 1
    return img, fixed


def snap_palette_oklab(img: "Image.Image", palette: list[tuple[int, int, int]]) -> "Image.Image":
    pal_lab = [(c, rgb_to_oklab(c)) for c in palette]
    cache: dict[tuple[int, int, int], tuple[int, int, int]] = {}
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            rgb = (r, g, b)
            mapped = cache.get(rgb)
            if mapped is None:
                l0, a0, b0 = rgb_to_oklab(rgb)
                mapped = min(
                    pal_lab,
                    key=lambda item: (l0 - item[1][0]) ** 2 + (a0 - item[1][1]) ** 2 + (b0 - item[1][2]) ** 2,
                )[0]
                cache[rgb] = mapped
            px[x, y] = (mapped[0], mapped[1], mapped[2], 255)
    return img


def main() -> int:
    if Image is None:
        print("ERROR: Pillow is required. Install with: pip install pillow", file=sys.stderr)
        return 2

    parser = argparse.ArgumentParser(description="Snap AI/mixel sprite art onto a clean 1x logical pixel grid.")
    parser.add_argument("input", help="Input sprite image (PNG/WebP)")
    parser.add_argument("--out", required=True, help="Output PNG path")
    parser.add_argument("--pixel-size", type=int, default=0, help="Logical pixel block size (0 = auto-detect)")
    parser.add_argument("--max-scale", type=int, default=16, help="Max scale searched during auto-detect")
    parser.add_argument("--offset", default="", help="Manual grid offset 'ox,oy' (default: auto)")
    parser.add_argument("--alpha-threshold", type=int, default=128, help="Binary alpha cutoff (0-255)")
    parser.add_argument("--unfaker", action="store_true", help="Remove isolated 1px orphan noise")
    parser.add_argument("--palette", default=None, help="Optional palette.json for OKLab palette snap")
    parser.add_argument("--upscale", type=int, default=1, help="Integer NEAREST upscale factor for output preview")
    parser.add_argument("--report-out", default=None, help="Optional JSON report path")
    args = parser.parse_args()

    if args.upscale < 1:
        print("ERROR: --upscale must be an integer >= 1", file=sys.stderr)
        return 2
    if args.pixel_size < 0:
        print("ERROR: --pixel-size must be >= 0", file=sys.stderr)
        return 2

    img = Image.open(args.input).convert("RGBA")
    src_w, src_h = img.size
    scale = args.pixel_size if args.pixel_size > 0 else detect_pixel_size(img, args.max_scale)

    if args.offset:
        parts = args.offset.split(",")
        if len(parts) != 2:
            print("ERROR: --offset must be formatted as 'ox,oy'", file=sys.stderr)
            return 2
        ox, oy = int(parts[0]) % max(1, scale), int(parts[1]) % max(1, scale)
    else:
        ox, oy = detect_offset(img, scale)

    snapped = snap_to_grid(img, scale, ox, oy, args.alpha_threshold)
    orphans_fixed = 0
    if args.unfaker:
        snapped, orphans_fixed = remove_cardinal_orphans(snapped)

    palette_size = 0
    if args.palette:
        palette = load_palette(Path(args.palette))
        palette_size = len(palette)
        snapped = snap_palette_oklab(snapped, palette)

    log_w, log_h = snapped.size
    unique_colors = len({p[:3] for p in snapped.getdata() if p[3] > 0})

    out_img = snapped if args.upscale == 1 else snapped.resize((log_w * args.upscale, log_h * args.upscale), Image.NEAREST)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_img.save(out_path)

    report = {
        "input": str(args.input),
        "output": str(out_path),
        "sourceSize": [src_w, src_h],
        "detectedScale": scale,
        "offset": [ox, oy],
        "logicalSize": [log_w, log_h],
        "upscale": args.upscale,
        "outputSize": list(out_img.size),
        "uniqueOpaqueColors": unique_colors,
        "orphansFixed": orphans_fixed,
        "paletteColors": palette_size,
    }
    if args.report_out:
        rp = Path(args.report_out)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(
        f"OK: {src_w}x{src_h} -> {log_w}x{log_h} (scale={scale} offset={ox},{oy} "
        f"colors={unique_colors} orphans={orphans_fixed} upscale={args.upscale}x) -> {out_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
