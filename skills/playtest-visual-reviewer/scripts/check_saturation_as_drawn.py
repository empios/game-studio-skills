#!/usr/bin/env python3
"""Audit as-drawn HSV saturation, highlight clipping, and amber cast on rendered screenshots."""

from __future__ import annotations

import argparse
import colorsys
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore


def percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return 0.0
    idx = min(len(sorted_vals) - 1, max(0, int(round((pct / 100.0) * (len(sorted_vals) - 1)))))
    return sorted_vals[idx]


def analyze_image(
    path: Path,
    ignore_near_black: float,
    high_sat_cutoff: float,
    high_sat_min_val: float,
    clip_level: int,
    heatmap_out: Path | None,
) -> dict:
    img = Image.open(path).convert("RGB")
    w, h = img.size
    pixels = list(img.getdata())
    total = len(pixels)

    sats: list[float] = []
    lumas: list[float] = []
    high_sat_count = 0
    clipped_count = 0
    warm_sum = 0.0
    midtone_count = 0

    heat_pixels: list[tuple[int, int, int]] | None = [] if heatmap_out else None

    for r, g, b in pixels:
        rf, gf, bf = r / 255.0, g / 255.0, b / 255.0
        _, s, v = colorsys.rgb_to_hsv(rf, gf, bf)
        luma = 0.2126 * rf + 0.7152 * gf + 0.0722 * bf
        lumas.append(luma)

        is_clipped = min(r, g, b) >= clip_level
        if is_clipped:
            clipped_count += 1

        is_high_sat = (s >= high_sat_cutoff and v >= high_sat_min_val)
        if is_high_sat:
            high_sat_count += 1

        if v > ignore_near_black:
            sats.append(s)

        if 0.15 <= luma <= 0.85:
            warm_sum += (rf - bf)
            midtone_count += 1

        if heat_pixels is not None:
            if is_clipped:
                heat_pixels.append((0, 255, 255))
            elif is_high_sat:
                heat_pixels.append((255, 0, 220))
            else:
                gray = int(luma * 140)
                heat_pixels.append((gray, gray, gray))

    if heatmap_out and heat_pixels is not None:
        hm = Image.new("RGB", (w, h))
        hm.putdata(heat_pixels)
        heatmap_out.parent.mkdir(parents=True, exist_ok=True)
        hm.save(heatmap_out)

    sats.sort()
    mean_sat = sum(sats) / max(1, len(sats))
    p95_sat = percentile(sats, 95.0)
    high_sat_frac = high_sat_count / max(1, total)
    clip_frac = clipped_count / max(1, total)
    mean_luma = sum(lumas) / max(1, total)
    warm_bias = warm_sum / max(1, midtone_count)

    return {
        "file": str(path),
        "size": [w, h],
        "sampledLitPixels": len(sats),
        "meanSat": round(mean_sat, 4),
        "p95Sat": round(p95_sat, 4),
        "highSatFrac": round(high_sat_frac, 4),
        "clippedWhiteFrac": round(clip_frac, 4),
        "meanLuma": round(mean_luma, 4),
        "warmBiasRB": round(warm_bias, 4),
    }


def main() -> int:
    if Image is None:
        print("ERROR: Pillow is required. Install with: pip install pillow", file=sys.stderr)
        return 2

    parser = argparse.ArgumentParser(
        description="Check as-drawn saturation, highlight clipping, and amber cast on game screenshots."
    )
    parser.add_argument("images", nargs="+", help="One or more rendered PNG/WebP screenshots")
    parser.add_argument("--max-mean-sat", type=float, default=0.42)
    parser.add_argument("--max-p95-sat", type=float, default=0.78)
    parser.add_argument("--max-high-sat-frac", type=float, default=0.15)
    parser.add_argument("--high-sat-cutoff", type=float, default=0.75)
    parser.add_argument("--high-sat-min-val", type=float, default=0.25)
    parser.add_argument("--max-clip-frac", type=float, default=0.04)
    parser.add_argument("--clip-level", type=int, default=248)
    parser.add_argument("--max-warm-bias", type=float, default=None, help="Optional upper limit on mean (R-B) in midtones (flags yellow/amber cast)")
    parser.add_argument("--ignore-near-black", type=float, default=0.08, help="Ignore shadows with V <= cutoff when averaging saturation")
    parser.add_argument("--heatmap-out", default=None, help="Diagnostic heatmap PNG (only for single input image)")
    parser.add_argument("--json-out", default=None, help="Optional JSON report path")
    args = parser.parse_args()

    if args.heatmap_out and len(args.images) != 1:
        print("ERROR: --heatmap-out supports exactly one input image", file=sys.stderr)
        return 2

    results: list[dict] = []
    any_fail = False
    for raw in args.images:
        p = Path(raw)
        if not p.exists():
            print(f"ERROR: image not found: {p}", file=sys.stderr)
            return 2
        hm = Path(args.heatmap_out) if args.heatmap_out else None
        metrics = analyze_image(
            p, args.ignore_near_black, args.high_sat_cutoff, args.high_sat_min_val, args.clip_level, hm
        )
        issues: list[str] = []
        if metrics["meanSat"] > args.max_mean_sat:
            issues.append(f"meanSat {metrics['meanSat']:.3f} > {args.max_mean_sat:.3f}")
        if metrics["p95Sat"] > args.max_p95_sat:
            issues.append(f"p95Sat {metrics['p95Sat']:.3f} > {args.max_p95_sat:.3f}")
        if metrics["highSatFrac"] > args.max_high_sat_frac:
            issues.append(f"highSatFrac {metrics['highSatFrac']:.3f} > {args.max_high_sat_frac:.3f}")
        if metrics["clippedWhiteFrac"] > args.max_clip_frac:
            issues.append(f"clippedWhiteFrac {metrics['clippedWhiteFrac']:.3f} > {args.max_clip_frac:.3f}")
        if args.max_warm_bias is not None and metrics["warmBiasRB"] > args.max_warm_bias:
            issues.append(f"warmBiasRB {metrics['warmBiasRB']:.3f} > {args.max_warm_bias:.3f} (possible amber/yellow cast)")

        metrics["status"] = "FAIL" if issues else "PASS"
        metrics["issues"] = issues
        results.append(metrics)
        if issues:
            any_fail = True

        print(
            f"[{metrics['status']}] {p.name}  mean_sat={metrics['meanSat']:.3f}  p95_sat={metrics['p95Sat']:.3f}  "
            f"high_sat={metrics['highSatFrac']*100:.1f}%  clipped={metrics['clippedWhiteFrac']*100:.1f}%  "
            f"warm_rb={metrics['warmBiasRB']:+.3f}  luma={metrics['meanLuma']:.3f}"
        )
        for msg in issues:
            print(f"  - {msg}", file=sys.stderr)

    if args.json_out:
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps({"results": results}, indent=2) + "\n", encoding="utf-8")

    return 1 if any_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
