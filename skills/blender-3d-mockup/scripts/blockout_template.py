#!/usr/bin/env python3
"""Reproducible Blender bpy greybox/blockout generator and clay/silhouette/turntable renderer.

Usage:
  blender --background --python blockout_template.py -- --out ./renders --save ./blockout.blend --engine CYCLES --turntable 8
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

try:
    import bpy  # type: ignore
except ImportError:
    bpy = None


COLLECTIONS = ("REF", "BLOCKOUT", "LOW", "HIGH", "COLLISION", "SOCKETS")


def parse_args(argv: list[str]) -> argparse.Namespace:
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Build calibrated Blender greybox and render review views.")
    parser.add_argument("--out", default="./renders", help="Output directory for PNG renders")
    parser.add_argument("--save", default="./blockout.blend", help="Output .blend master path")
    parser.add_argument("--engine", default="CYCLES", choices=("CYCLES", "BLENDER_WORKBENCH"), help="Render engine")
    parser.add_argument("--turntable", type=int, default=8, help="Number of turntable clay frames")
    parser.add_argument("--res", type=int, default=768, help="Square render resolution")
    parser.add_argument("--width", type=float, default=1.4, help="Placeholder bulkhead width (m)")
    parser.add_argument("--depth", type=float, default=0.35, help="Placeholder bulkhead depth (m)")
    parser.add_argument("--height", type=float, default=2.4, help="Placeholder bulkhead height (m)")
    return parser.parse_args(argv)


def ensure_collection(name: str):
    if name in bpy.data.collections:
        col = bpy.data.collections[name]
    else:
        col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(col)
    return col


def link_only_to(obj, col) -> None:
    for existing in list(obj.users_collection):
        existing.objects.unlink(obj)
    col.objects.link(obj)


def make_material(name: str, rgba: tuple[float, float, float, float], roughness: float = 0.7):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
    return mat


def build_scene(args: argparse.Namespace) -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0

    cols = {name: ensure_collection(name) for name in COLLECTIONS}

    # REF: 2.0m ruler placed beside asset at x = -1.3m.
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.3, 0.0, 1.0))
    ruler = bpy.context.active_object
    ruler.name = "REF_Ruler_2m"
    ruler.scale = (0.08, 0.08, 2.0)
    ruler.data.materials.append(make_material("MAT_RefRuler", (0.85, 0.55, 0.15, 1.0), 0.5))
    link_only_to(ruler, cols["REF"])

    # BLOCKOUT: parametric bulkhead door/frame mockup in metres.
    clay_mat = make_material("MAT_Clay", (0.58, 0.58, 0.56, 1.0), 0.75)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, args.height / 2.0))
    body = bpy.context.active_object
    body.name = "BLK_MainBody"
    body.scale = (args.width, args.depth, args.height)
    body.data.materials.append(clay_mat)
    link_only_to(body, cols["BLOCKOUT"])

    # Ground plane for contact shadow check.
    bpy.ops.mesh.primitive_plane_add(size=12.0, location=(0.0, 0.0, 0.0))
    ground = bpy.context.active_object
    ground.name = "REF_Ground"
    ground.data.materials.append(make_material("MAT_Ground", (0.18, 0.18, 0.19, 1.0), 0.9))
    link_only_to(ground, cols["REF"])

    # Camera pivot + lighting.
    pivot = bpy.data.objects.new("CAM_Pivot", None)
    pivot.location = (0.0, 0.0, args.height * 0.5)
    cols["REF"].objects.link(pivot)

    cam_data = bpy.data.cameras.new("ReviewCamera")
    cam_data.lens = 50.0
    cam = bpy.data.objects.new("ReviewCamera", cam_data)
    cam.location = (0.0, -5.2, args.height * 0.15)
    cam.rotation_euler = (math.radians(86.0), 0.0, 0.0)
    cam.parent = pivot
    cols["REF"].objects.link(cam)
    scene.camera = cam

    light_data = bpy.data.lights.new("KeyLight", type="AREA")
    light_data.energy = 300.0
    light_data.size = 3.0
    light = bpy.data.objects.new("KeyLight", light_data)
    light.location = (3.5, -4.0, 4.5)
    light.rotation_euler = (math.radians(48.0), 0.0, math.radians(38.0))
    cols["REF"].objects.link(light)

    scene.render.engine = args.engine
    scene.render.resolution_x = args.res
    scene.render.resolution_y = args.res
    scene.render.image_settings.file_format = "PNG"
    if args.engine == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = 16

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Render clay turntable.
    frames = max(1, args.turntable)
    for idx in range(frames):
        pivot.rotation_euler.z = (2.0 * math.pi * idx) / frames
        scene.render.filepath = str(out_dir / f"clay_turntable_{idx:02d}.png")
        bpy.ops.render.render(write_still=True)

    # Save master .blend.
    save_path = Path(args.save).resolve()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(save_path))
    print(f"OK: saved {save_path} and {frames} clay renders in {out_dir}")


def main() -> int:
    if bpy is None:
        print("ERROR: run this script inside Blender: blender --background --python blockout_template.py -- ...", file=sys.stderr)
        return 2
    args = parse_args(sys.argv)
    build_scene(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
