#!/usr/bin/env python3
"""Validate disjoint material palette ramps and optional sprite palette conformance."""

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


def to_hex(rgb: tuple[int, int, int]) -> str:
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def rel_luminance(rgb: tuple[int, int, int]) -> float:
    def lin(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])


def validate_palette(data: dict) -> tuple[list[str], dict[str, str], dict[str, int]]:
    errors: list[str] = []
    color_owner: dict[tuple[int, int, int], str] = {}
    hex_owner: dict[str, str] = {}

    outline_raw = data.get("outline")
    if outline_raw:
        outline_rgb = parse_hex(outline_raw)
        color_owner[outline_rgb] = "outline"
        hex_owner[to_hex(outline_rgb)] = "outline"

    ramps = data.get("ramps")
    if not isinstance(ramps, dict) or not ramps:
        errors.append("palette JSON must define a non-empty 'ramps' object")
        return errors, hex_owner, {}

    ramp_sizes: dict[str, int] = {}
    for ramp_name, entries in ramps.items():
        if not isinstance(entries, list) or not entries:
            errors.append(f"ramp '{ramp_name}' must be a non-empty list of #RRGGBB strings")
            continue
        ramp_sizes[ramp_name] = len(entries)
        prev_luma: float | None = None
        seen_in_ramp: set[tuple[int, int, int]] = set()
        for step_idx, raw in enumerate(entries):
            rgb = parse_hex(raw)
            hx = to_hex(rgb)
            if rgb in seen_in_ramp:
                errors.append(f"ramp '{ramp_name}' repeats color {hx} at step {step_idx}")
            seen_in_ramp.add(rgb)

            prev_owner = color_owner.get(rgb)
            if prev_owner is not None and prev_owner != ramp_name:
                errors.append(f"color collision: {hx} shared between '{prev_owner}' and '{ramp_name}'")
            else:
                color_owner[rgb] = ramp_name
                hex_owner[hx] = ramp_name

            luma = rel_luminance(rgb)
            if prev_luma is not None and luma <= prev_luma:
                errors.append(
                    f"ramp '{ramp_name}' not strictly increasing in luminance at step {step_idx} "
                    f"({hx}: {luma:.4f} <= {prev_luma:.4f})"
                )
            prev_luma = luma

    return errors, hex_owner, ramp_sizes


def check_sprite(image_path: Path, hex_owner: dict[str, str], max_off_palette: int) -> tuple[list[str], dict]:
    if Image is None:
        raise RuntimeError("Pillow is required for --image checks. Install with: pip install pillow")
    img = Image.open(image_path).convert("RGBA")
    ramp_counts: Counter[str] = Counter()
    off_palette: Counter[str] = Counter()
    opaque_total = 0

    for r, g, b, a in img.getdata():
        if a < 128:
            continue
        opaque_total += 1
        hx = to_hex((r, g, b))
        owner = hex_owner.get(hx)
        if owner is None:
            off_palette[hx] += 1
        else:
            ramp_counts[owner] += 1

    off_total = sum(off_palette.values())
    errors: list[str] = []
    if off_total > max_off_palette:
        top_bad = ", ".join(f"{c}({n})" for c, n in off_palette.most_common(6))
        errors.append(
            f"{image_path.name}: {off_total} off-palette opaque pixels (max {max_off_palette}): {top_bad}"
        )
    return errors, {
        "image": str(image_path),
        "opaquePixels": opaque_total,
        "offPalettePixels": off_total,
        "offPaletteTop": dict(off_palette.most_common(10)),
        "rampCoverage": dict(ramp_counts),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify disjoint material palette ramps and optional sprite conformance."
    )
    parser.add_argument("palette", help="Path to disjoint palette JSON ({outline, ramps: {...}})")
    parser.add_argument("--image", default=None, help="Optional sprite PNG/WebP to verify against palette")
    parser.add_argument("--max-off-palette", type=int, default=0, help="Allowed off-palette opaque pixels")
    parser.add_argument("--json-out", default=None, help="Optional JSON report path")
    args = parser.parse_args()

    try:
        data = json.loads(Path(args.palette).read_text(encoding="utf-8"))
        errors, hex_owner, ramp_sizes = validate_palette(data)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    sprite_report = None
    if args.image:
        try:
            img_errors, sprite_report = check_sprite(Path(args.image), hex_owner, args.max_off_palette)
            errors.extend(img_errors)
        except RuntimeError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    status = "FAIL" if errors else "PASS"
    report = {
        "status": status,
        "palette": str(args.palette),
        "totalColors": len(hex_owner),
        "rampSizes": ramp_sizes,
        "errors": errors,
    }
    if sprite_report is not None:
        report["sprite"] = sprite_report

    if args.json_out:
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    extra = ""
    if sprite_report is not None:
        extra = f"  opaque={sprite_report['opaquePixels']}  off_palette={sprite_report['offPalettePixels']}"
    print(f"[{status}] {Path(args.palette).name}  ramps={len(ramp_sizes)}  colors={len(hex_owner)}{extra}")
    for err in errors:
        print(f"  - {err}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
