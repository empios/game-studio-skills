#!/usr/bin/env python3
"""Syndicate selected skills/packs into a game project with SHA-256 drift detection."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_NAME = ".game-studio-sync.json"


def tree_hashes(directory: Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for file_path in sorted(directory.rglob("*")):
        if not file_path.is_file() or "__pycache__" in file_path.parts:
            continue
        rel = file_path.relative_to(directory).as_posix()
        hashes[rel] = hashlib.sha256(file_path.read_bytes()).hexdigest()
    return hashes


def resolve_items(skills_csv: str, packs_csv: str) -> list[tuple[str, Path]]:
    items: list[tuple[str, Path]] = []
    if skills_csv.strip():
        for slug in (s.strip() for s in skills_csv.split(",") if s.strip()):
            if slug == "ALL":
                for d in sorted((ROOT / "skills").iterdir()):
                    if (d / "SKILL.md").is_file():
                        items.append((d.name, d))
                continue
            src = ROOT / "skills" / slug
            if not (src / "SKILL.md").is_file():
                raise SystemExit(f"ERROR: skill not found: {slug}")
            items.append((slug, src))
    if packs_csv.strip():
        for pack in (p.strip() for p in packs_csv.split(",") if p.strip()):
            src = ROOT / "packs" / pack
            if not (src / "SKILL.md").is_file():
                raise SystemExit(f"ERROR: pack not found: {pack}")
            items.append((src.name, src))
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync game-studio-skills into a target project.")
    parser.add_argument("--target", required=True, help="Target skills directory in the game repo")
    parser.add_argument("--profile", default="", help="Named module profile from profiles.json (indie/indie-godot, indie-core, aa, aa-multiplayer, aaa, web-rpg, web-rpg-mobile, mobile, multiplayer, indie-blood)")
    parser.add_argument("--skills", default="", help="Comma-separated skill slugs (or ALL)")
    parser.add_argument("--packs", default="", help="Comma-separated pack paths, e.g. engines/godot-4,engines/unreal-engine-5")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without modifying files")
    parser.add_argument("--check", action="store_true", help="Fail if target drifts from SSOT")
    args = parser.parse_args()

    skills_csv = args.skills
    packs_csv = args.packs
    if args.profile:
        profiles_path = ROOT / "profiles.json"
        profiles_data = json.loads(profiles_path.read_text(encoding="utf-8")).get("profiles", {})
        if args.profile not in profiles_data:
            print(f"ERROR: unknown profile '{args.profile}' (available: {', '.join(sorted(profiles_data))})", file=sys.stderr)
            return 2
        prof = profiles_data[args.profile]
        prof_skills = ",".join(prof.get("skills", []))
        prof_packs = ",".join(prof.get("packs", []))
        skills_csv = ",".join(x for x in (prof_skills, skills_csv) if x)
        packs_csv = ",".join(x for x in (prof_packs, packs_csv) if x)

    target_root = Path(args.target).resolve()
    items = resolve_items(skills_csv, packs_csv)
    if not items:
        print("ERROR: pass --profile, --skills and/or --packs", file=sys.stderr)
        return 2

    drifted: list[str] = []
    manifest_entries: dict[str, dict[str, str]] = {}

    for slug, src_dir in items:
        src_hashes = tree_hashes(src_dir)
        dst_dir = target_root / slug
        manifest_entries[slug] = src_hashes

        if args.check:
            if not dst_dir.exists():
                drifted.append(f"{slug}: missing in target")
                continue
            dst_hashes = tree_hashes(dst_dir)
            if dst_hashes != src_hashes:
                changed = sorted(set(src_hashes) ^ set(dst_hashes) | {
                    k for k in set(src_hashes) & set(dst_hashes) if src_hashes[k] != dst_hashes[k]
                })
                drifted.append(f"{slug}: drifted files {changed}")
            continue

        if args.dry_run:
            print(f"[DRY-RUN] sync {src_dir.relative_to(ROOT)} -> {dst_dir} ({len(src_hashes)} files)")
            continue

        if dst_dir.exists():
            shutil.rmtree(dst_dir)
        dst_dir.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src_dir, dst_dir, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"SYNCED {slug} -> {dst_dir} ({len(src_hashes)} files)")

    if args.check:
        if drifted:
            print("DRIFT DETECTED:", file=sys.stderr)
            for d in drifted:
                print(f"  - {d}", file=sys.stderr)
            return 1
        print(f"OK: {len(items)} skills match SSOT.")
        return 0

    if not args.dry_run:
        target_root.mkdir(parents=True, exist_ok=True)
        manifest_path = target_root / MANIFEST_NAME
        manifest_path.write_text(
            json.dumps({"source": "empios/game-studio-skills", "skills": manifest_entries}, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        print(f"WROTE manifest: {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
