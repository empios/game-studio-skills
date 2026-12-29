#!/usr/bin/env python3
"""Deterministic procedural PBR-style UI texture & 9-slice WebP asset synthesizer for BloodUI.

Produces mathematically symmetrical, crisp, text-free tactical hardware textures inspired by
Alien Isolation, Dead Space, Inscryption, and Signalis: brushed anodized olive-steel, subtle
patina, micro-scratches, chamfered specular bevels, recessed AO wells, and oxidized brass rivets.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT_DIR = Path(__file__).resolve().parent.parent / "web" / "assets" / "ui"


def clamp(v: float, lo: float = 0.0, hi: float = 255.0) -> int:
    return int(lo if v < lo else hi if v > hi else v)


def lerp_rgb(a: tuple[int, int, int], b: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(a[0] + (b[0] - a[0]) * t),
        int(a[1] + (b[1] - a[1]) * t),
        int(a[2] + (b[2] - a[2]) * t),
    )


def make_brushed_steel(w: int, h: int, base: tuple[int, int, int], contrast: float, seed: int, seamless: bool = True) -> Image.Image:
    rng = random.Random(seed)
    img = Image.new("RGB", (w, h))
    px = img.load()

    # Horizontal brushed band streaks + low-frequency patina waves.
    row_bias = [rng.gauss(0.0, contrast * 0.55) for _ in range(h)]
    if seamless:
        # Smooth seam vertically
        row_bias = [
            0.5 * row_bias[y] + 0.25 * row_bias[(y - 1) % h] + 0.25 * row_bias[(y + 1) % h]
            for y in range(h)
        ]

    for y in range(h):
        wy = (y / h) * math.tau
        pat_y = math.sin(wy * 2.0 + 0.4) * 0.4 + math.cos(wy * 5.0 - 0.9) * 0.25
        rb = row_bias[y]
        for x in range(w):
            wx = (x / w) * math.tau
            pat = (math.sin(wx * 2.0 + wy * 1.0) * 0.35 + pat_y) * contrast * 0.45
            grain = rng.gauss(0.0, contrast * 0.35)
            d = rb + pat + grain
            px[x, y] = (clamp(base[0] + d), clamp(base[1] + d * 1.03), clamp(base[2] + d * 0.94))

    # Motion-like horizontal brushed pass (wrapped safely when seamless).
    draw = ImageDraw.Draw(img, "RGBA")
    n_streaks = int((w * h) / 220)
    for _ in range(n_streaks):
        sy = rng.randrange(h)
        sx = rng.randrange(w)
        ln = rng.randint(18, max(24, w // 3))
        bright = rng.random() > 0.52
        alpha = rng.randint(7, 18)
        col = (198, 206, 190, alpha) if bright else (6, 8, 7, alpha + 8)
        if sx + ln < w:
            draw.line([(sx, sy), (sx + ln, sy)], fill=col, width=1)
        elif seamless:
            rem = (sx + ln) - w
            draw.line([(sx, sy), (w - 1, sy)], fill=col, width=1)
            draw.line([(0, sy), (rem, sy)], fill=col, width=1)

    # Subtle diagonal wear micro-scratches.
    for _ in range(max(10, (w * h) // 5200)):
        sx = rng.randrange(w)
        sy = rng.randrange(h)
        ang = rng.uniform(-0.6, 0.6)
        ln = rng.randint(10, 38)
        ex = sx + math.cos(ang) * ln
        ey = sy + math.sin(ang) * ln
        draw.line([(sx, sy), (ex, ey)], fill=(185, 190, 174, rng.randint(10, 22)), width=1)

    return img


def draw_rivet(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int = 5) -> None:
    # Recessed dark socket
    draw.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), fill=(8, 10, 9, 255))
    # Oxidized brass dome
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(92, 82, 58, 255), outline=(42, 38, 28, 255))
    # Top-left directional specular tick
    draw.arc((cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1), start=195, end=310, fill=(176, 158, 114, 210), width=1)
    # Recessed hex/slit screw mark
    draw.line([(cx - r + 2, cy), (cx + r - 2, cy)], fill=(28, 26, 20, 220), width=1)


def chamfer_poly(x0: int, y0: int, x1: int, y1: int, ch: int) -> list[tuple[int, int]]:
    return [
        (x0 + ch, y0),
        (x1 - ch, y0),
        (x1, y0 + ch),
        (x1, y1 - ch),
        (x1 - ch, y1),
        (x0 + ch, y1),
        (x0, y1 - ch),
        (x0, y0 + ch),
    ]


def build_panel_frame() -> dict:
    size = 256
    ch = 18
    metal = make_brushed_steel(size, size, (36, 44, 39), contrast=7.5, seed=101, seamless=False)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    md.polygon(chamfer_poly(0, 0, size - 1, size - 1, ch), fill=255)
    img.paste(metal, (0, 0), mask)

    d = ImageDraw.Draw(img, "RGBA")
    # Outer beveled rim highlights (NW lit, SE shadowed)
    pts = chamfer_poly(1, 1, size - 2, size - 2, ch)
    d.line([pts[7], pts[0], pts[1], pts[2]], fill=(108, 124, 112, 220), width=2)
    d.line([pts[2], pts[3], pts[4], pts[5]], fill=(10, 13, 11, 235), width=2)
    d.line([pts[5], pts[6], pts[7]], fill=(16, 20, 17, 235), width=2)
    d.line([pts[7], pts[0]], fill=(92, 108, 96, 220), width=2)

    # Oxidized brass hairline accent groove
    ip = chamfer_poly(10, 10, size - 11, size - 11, ch - 4)
    d.polygon(ip, outline=(120, 104, 68, 120))

    # Recessed dark charcoal interior bay (safe for 9-slice stretching!)
    pad = 24
    inner_steel = make_brushed_steel(size - pad * 2, size - pad * 2, (15, 20, 17), contrast=3.2, seed=102, seamless=False)
    imask = Image.new("L", (size - pad * 2, size - pad * 2), 0)
    imd = ImageDraw.Draw(imask)
    imd.polygon(chamfer_poly(0, 0, size - pad * 2 - 1, size - pad * 2 - 1, 8), fill=255)
    img.paste(inner_steel, (pad, pad), imask)

    # Inner AO bevel
    bd = chamfer_poly(pad, pad, size - pad - 1, size - pad - 1, 8)
    d.line([bd[7], bd[0], bd[1], bd[2]], fill=(5, 7, 6, 240), width=3)
    d.line([bd[2], bd[3], bd[4], bd[5], bd[6], bd[7]], fill=(68, 82, 74, 170), width=2)

    # Corner brass rivets symmetrically aligned inside slice margin (32px)
    for rx, ry in [(16, 16), (size - 17, 16), (16, size - 17), (size - 17, size - 17)]:
        draw_rivet(d, rx, ry, 4)

    # Subtle cardinal seam tick marks on outer flange
    d.rectangle((size // 2 - 14, 4, size // 2 + 14, 6), fill=(154, 134, 86, 110))
    d.rectangle((size // 2 - 14, size - 7, size // 2 + 14, size - 5), fill=(90, 82, 58, 95))
    d.rectangle((4, size // 2 - 14, 6, size // 2 + 14), fill=(154, 134, 86, 100))
    d.rectangle((size - 7, size // 2 - 14, size - 5, size // 2 + 14), fill=(90, 82, 58, 90))

    path = OUT_DIR / "ui_panel_frame.webp"
    img.save(path, "WEBP", quality=90, method=6)
    return {"file": "./assets/ui/ui_panel_frame.webp", "w": size, "h": size, "slice": 34}


def build_surface_steel() -> dict:
    size = 256
    img = make_brushed_steel(size, size, (21, 26, 23), contrast=6.5, seed=202, seamless=True)
    path = OUT_DIR / "ui_surface_steel.webp"
    img.save(path, "WEBP", quality=86, method=6)
    return {"file": "./assets/ui/ui_surface_steel.webp", "w": size, "h": size, "tileable": True}


def build_button_plate() -> dict:
    w, h = 256, 80
    ch = 11
    metal = make_brushed_steel(w, h, (40, 49, 43), contrast=8.0, seed=303, seamless=False)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(chamfer_poly(0, 0, w - 1, h - 1, ch), fill=255)
    img.paste(metal, (0, 0), mask)

    d = ImageDraw.Draw(img, "RGBA")
    # Vertical subtle brushed metallic sheen
    for y in range(h):
        if y < h // 2:
            a = int(28 * (1 - y / (h / 2)))
            d.line([(4, y), (w - 5, y)], fill=(190, 206, 188, a))
        else:
            a = int(38 * ((y - h / 2) / (h / 2)))
            d.line([(4, y), (w - 5, y)], fill=(4, 6, 5, a))

    # Crisp outer rim
    op = chamfer_poly(1, 1, w - 2, h - 2, ch)
    d.line([op[7], op[0], op[1], op[2]], fill=(138, 152, 136, 215), width=2)
    d.line([op[2], op[3], op[4], op[5], op[6], op[7]], fill=(10, 12, 11, 240), width=2)

    # Recessed dark center plate
    pad = 8
    center = make_brushed_steel(w - pad * 2, h - pad * 2, (20, 27, 23), contrast=3.8, seed=304, seamless=False)
    cm = Image.new("L", (w - pad * 2, h - pad * 2), 0)
    ImageDraw.Draw(cm).polygon(chamfer_poly(0, 0, w - pad * 2 - 1, h - pad * 2 - 1, 6), fill=255)
    img.paste(center, (pad, pad), cm)

    ip = chamfer_poly(pad, pad, w - pad - 1, h - pad - 1, 6)
    d.polygon(ip, outline=(170, 148, 92, 135))
    # Tiny side brass pins
    for rx, ry in [(15, h // 2), (w - 16, h // 2)]:
        draw_rivet(d, rx, ry, 3)

    path = OUT_DIR / "ui_button_plate.webp"
    img.save(path, "WEBP", quality=90, method=6)
    return {"file": "./assets/ui/ui_button_plate.webp", "w": w, "h": h, "sliceX": 26, "sliceY": 16}


def build_card_dossier() -> dict:
    w, h = 288, 384
    ch = 16
    metal = make_brushed_steel(w, h, (38, 46, 40), contrast=8.0, seed=404, seamless=False)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(chamfer_poly(0, 0, w - 1, h - 1, ch), fill=255)
    img.paste(metal, (0, 0), mask)

    d = ImageDraw.Draw(img, "RGBA")
    op = chamfer_poly(1, 1, w - 2, h - 2, ch)
    d.line([op[7], op[0], op[1], op[2]], fill=(122, 136, 120, 225), width=2)
    d.line([op[2], op[3], op[4], op[5], op[6], op[7]], fill=(10, 12, 10, 240), width=2)

    # Inner brass hairline border
    d.polygon(chamfer_poly(7, 7, w - 8, h - 8, ch - 4), outline=(146, 126, 78, 120))

    # Upper recessed artwork well (y=18..206)
    d.rectangle((16, 18, w - 17, 206), fill=(9, 12, 10, 255), outline=(66, 78, 70, 220), width=2)
    d.line([(17, 19), (w - 18, 19)], fill=(3, 4, 4, 245), width=3)
    d.line([(17, 20), (17, 205)], fill=(3, 4, 4, 230), width=2)

    # Divider machined steel bar
    div = make_brushed_steel(w - 28, 12, (48, 56, 50), contrast=6.0, seed=405, seamless=False)
    img.paste(div, (14, 212))
    d.line([(14, 212), (w - 15, 212)], fill=(126, 138, 122, 190), width=1)
    d.line([(14, 223), (w - 15, 223)], fill=(10, 12, 10, 235), width=1)
    # Subtle brass hazard ticks on divider edges
    for tx in (20, 28, w - 34, w - 26):
        d.polygon([(tx, 214), (tx + 5, 214), (tx + 2, 221), (tx - 3, 221)], fill=(192, 148, 52, 185))

    # Lower flat slate text bay (y=230..366)
    bay = make_brushed_steel(w - 32, 136, (15, 19, 17), contrast=3.0, seed=406, seamless=False)
    img.paste(bay, (16, 230))
    d.rectangle((16, 230, w - 17, 366), outline=(54, 64, 57, 210), width=1)

    for rx, ry in [(14, 14), (w - 15, 14), (14, h - 15), (w - 15, h - 15)]:
        draw_rivet(d, rx, ry, 4)

    path = OUT_DIR / "ui_card_dossier.webp"
    img.save(path, "WEBP", quality=90, method=6)
    return {"file": "./assets/ui/ui_card_dossier.webp", "w": w, "h": h}


def build_slot_bezel() -> dict:
    size = 128
    ch = 10
    metal = make_brushed_steel(size, size, (42, 50, 44), contrast=7.5, seed=505, seamless=False)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).polygon(chamfer_poly(0, 0, size - 1, size - 1, ch), fill=255)
    img.paste(metal, (0, 0), mask)

    d = ImageDraw.Draw(img, "RGBA")
    op = chamfer_poly(1, 1, size - 2, size - 2, ch)
    d.line([op[7], op[0], op[1], op[2]], fill=(120, 134, 120, 215), width=2)
    d.line([op[2], op[3], op[4], op[5], op[6], op[7]], fill=(8, 10, 9, 240), width=2)

    # Deep recessed obsidian bay
    pad = 13
    d.rectangle((pad, pad, size - pad - 1, size - pad - 1), fill=(8, 11, 9, 255))
    # Soft inner AO gradient
    for i in range(10):
        a = int(120 * (1 - i / 10))
        d.rectangle((pad + i, pad + i, size - pad - 1 - i, size - pad - 1 - i), outline=(2, 3, 2, a))
    # Subtle inner edge highlight at bottom-right
    d.line([(pad, size - pad), (size - pad, size - pad), (size - pad, pad)], fill=(78, 92, 82, 165), width=1)

    # Four oxidized brass corner alignment brackets
    c = (176, 152, 92, 185)
    t = 12
    o = 6
    d.line([(o, o + t), (o, o), (o + t, o)], fill=c, width=2)
    d.line([(size - o - t, o), (size - o, o), (size - o, o + t)], fill=c, width=2)
    d.line([(o, size - o - t), (o, size - o), (o + t, size - o)], fill=c, width=2)
    d.line([(size - o - t, size - o), (size - o, size - o), (size - o, size - o - t)], fill=c, width=2)

    path = OUT_DIR / "ui_slot_bezel.webp"
    img.save(path, "WEBP", quality=90, method=6)
    return {"file": "./assets/ui/ui_slot_bezel.webp", "w": size, "h": size, "slice": 22}


def build_crest_emblem() -> dict:
    # Supersample 2x for ultra-crisp anti-aliased octagon & prism edges!
    S = 512
    cx = cy = S // 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    def oct_pts(rad: float) -> list[tuple[float, float]]:
        return [
            (cx + math.cos(math.pi / 8 + k * math.pi / 4) * rad, cy + math.sin(math.pi / 8 + k * math.pi / 4) * rad)
            for k in range(8)
        ]

    # Outer dark medallion shadow ring
    d.polygon(oct_pts(234), fill=(9, 12, 10, 255))
    # Brushed steel octagon body
    steel = make_brushed_steel(S, S, (46, 56, 50), contrast=8.5, seed=606, seamless=False)
    om = Image.new("L", (S, S), 0)
    ImageDraw.Draw(om).polygon(oct_pts(222), fill=255)
    img.paste(steel, (0, 0), om)

    # Metallic bevel rim
    op = oct_pts(220)
    d.polygon(op, outline=(136, 150, 134, 210))
    d.line([op[4], op[5], op[6], op[7]], fill=(184, 198, 180, 175), width=5)
    d.line([op[0], op[1], op[2], op[3]], fill=(8, 10, 9, 210), width=6)

    # Oxidized brass inner ring
    d.ellipse((cx - 178, cy - 178, cx + 178, cy + 178), fill=(11, 15, 13, 255), outline=(170, 142, 82, 235), width=10)
    # Serum teal precision hairline
    d.ellipse((cx - 154, cy - 154, cx + 154, cy + 154), outline=(94, 194, 159, 185), width=3)

    # Subtle radial dial ticks (precision optical sight)
    for k in range(16):
        ang = k * (math.tau / 16)
        r0 = 132 if (k % 4 == 0) else 142
        r1 = 152
        d.line(
            [(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)],
            fill=(170, 142, 82, 200 if k % 4 == 0 else 110),
            width=4 if k % 4 == 0 else 2,
        )

    # Iconic faceted crimson-vermilion engineering drop / triangular prism
    top = (cx, cy - 118)
    mid_l = (cx - 78, cy + 28)
    mid_r = (cx + 78, cy + 28)
    bot = (cx, cy + 114)
    center = (cx, cy + 12)
    d.polygon([top, mid_l, center], fill=(228, 72, 62, 255))
    d.polygon([top, center, mid_r], fill=(168, 36, 32, 255))
    d.polygon([mid_l, bot, center], fill=(138, 26, 24, 255))
    d.polygon([center, bot, mid_r], fill=(92, 16, 16, 255))
    d.polygon([top, mid_l, bot, mid_r], outline=(248, 178, 142, 160))
    # Specular glint edge
    d.line([top, (cx - 28, cy - 52)], fill=(255, 224, 200, 220), width=5)

    # Small brass pins at octagon vertices
    for vx, vy in oct_pts(198):
        draw_rivet(d, int(vx), int(vy), 8)

    out = img.resize((256, 256), Image.Resampling.LANCZOS)
    path = OUT_DIR / "ui_crest_emblem.webp"
    out.save(path, "WEBP", quality=92, method=6)
    return {"file": "./assets/ui/ui_crest_emblem.webp", "w": 256, "h": 256}


def build_hazard_tape() -> dict:
    w, h = 128, 24
    img = Image.new("RGBA", (w, h), (22, 24, 20, 255))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(707)
    stripe_w = 16
    for sx in range(-h, w + h, stripe_w * 2):
        d.polygon([(sx, h), (sx + stripe_w, h), (sx + stripe_w + h, 0), (sx + h, 0)], fill=(190, 140, 38, 205))
    # Subtle scuffing / wear speckles
    for _ in range(280):
        px = rng.randrange(w)
        py = rng.randrange(h)
        d.point((px, py), fill=(16, 18, 15, rng.randint(50, 130)))
    # Top/bottom seam shadow
    d.line([(0, 0), (w, 0)], fill=(0, 0, 0, 180), width=2)
    d.line([(0, h - 1), (w, h - 1)], fill=(0, 0, 0, 180), width=2)

    path = OUT_DIR / "ui_hazard_tape.webp"
    img.save(path, "WEBP", quality=88, method=6)
    return {"file": "./assets/ui/ui_hazard_tape.webp", "w": w, "h": h, "tileable": True}


def build_scanline_overlay() -> dict:
    size = 128
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(808)
    for y in range(0, size, 4):
        d.line([(0, y), (size, y)], fill=(0, 0, 0, 24))
        d.line([(0, y + 1), (size, y + 1)], fill=(255, 255, 255, 6))
    for _ in range(420):
        d.point((rng.randrange(size), rng.randrange(size)), fill=(210, 220, 200, rng.randint(6, 14)))

    path = OUT_DIR / "ui_scanline_overlay.webp"
    img.save(path, "WEBP", quality=88, method=6)
    return {"file": "./assets/ui/ui_scanline_overlay.webp", "w": size, "h": size, "tileable": True}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {
        "version": "1.0.0",
        "generator": "scripts/generate-ui-assets.py",
        "assets": {
            "panelFrame": build_panel_frame(),
            "surfaceSteel": build_surface_steel(),
            "buttonPlate": build_button_plate(),
            "cardDossier": build_card_dossier(),
            "slotBezel": build_slot_bezel(),
            "crestEmblem": build_crest_emblem(),
            "hazardTape": build_hazard_tape(),
            "scanlineOverlay": build_scanline_overlay(),
        },
    }
    total = 0
    for key, info in manifest["assets"].items():
        p = OUT_DIR / Path(info["file"]).name
        sz = p.stat().st_size
        info["bytes"] = sz
        total += sz
        print(f"  {key:16s} -> {p.name:28s} ({info['w']}x{info['h']}, {sz:5d} B)")
    manifest["totalBytes"] = total
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Generated 8 UI WebP assets ({total / 1024:.1f} KiB total) -> {OUT_DIR}")


if __name__ == "__main__":
    main()
