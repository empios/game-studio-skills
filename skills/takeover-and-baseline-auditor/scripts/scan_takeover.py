#!/usr/bin/env python3
"""Read-only brownfield scanner for Gate G0 (takeover-and-baseline-auditor).

Inspects an existing game repository and emits a structured JSON baseline:
- Detected engine / stack signals
- Presence of key studio gate artifacts (G1-G6)
- Count of media assets lacking a provenance ledger
- Locale files missing humanized: true flags
- Common via-WWW / security risk hints (Date.now(), localStorage auth tokens)
- Recommended module profile from profiles.json and Entry Gate (G1..G6)
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

MEDIA_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".avif", ".wav", ".ogg", ".mp3", ".glb", ".gltf", ".fbx", ".blend", ".ttf", ".otf", ".woff2"}
IGNORE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", "target"}
CODE_EXTS = {".js", ".ts", ".mjs", ".cjs", ".py", ".go", ".rs", ".php"}


def iter_files(root: Path):
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in IGNORE_DIRS for part in p.relative_to(root).parts):
            continue
        yield p


def scan(root: Path) -> dict[str, object]:
    files = list(iter_files(root))
    rel_paths = [f.relative_to(root).as_posix() for f in files]
    rel_set = set(rel_paths)

    signals: list[str] = []
    if "project.godot" in rel_set:
        signals.append("godot")
    if "Cargo.toml" in rel_set:
        signals.append("rust")
    if any(p.endswith(".blood") for p in rel_paths):
        signals.append("blood-engine")
    if "package.json" in rel_set:
        signals.append("node-js")
    if any("Dockerfile" in p or p.endswith("docker-compose.yml") for p in rel_paths):
        signals.append("docker")
    if any(p.endswith(".sql") for p in rel_paths):
        signals.append("sql-db")
    if any(p.endswith((".uproject", ".umap")) for p in rel_paths):
        signals.append("unreal")
    if "ProjectSettings/ProjectVersion.txt" in rel_set:
        signals.append("unity")

    has_brief = any(p.endswith("game-brief.md") for p in rel_paths)
    has_mood = any(p.endswith("mood-dossier.md") for p in rel_paths)
    has_art_bible = any(p.endswith("art-bible.md") for p in rel_paths)
    has_ledger = any(p.endswith("provenance-ledger.json") for p in rel_paths)
    has_ci = any(p.startswith(".github/workflows/") and p.endswith((".yml", ".yaml")) for p in rel_paths)
    has_tests = any("/test" in f"/{p.lower()}" or p.lower().startswith("test") for p in rel_paths)

    media_count = sum(1 for f in files if f.suffix.lower() in MEDIA_EXTS)
    unhumanized_locales: dict[str, int] = {}
    for f in files:
        if f.suffix.lower() == ".json" and "locale" in f.as_posix().lower():
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    missing = sum(
                        1 for v in data.values()
                        if isinstance(v, dict) and "text" in v and not v.get("humanized")
                    )
                    if missing:
                        unhumanized_locales[f.relative_to(root).as_posix()] = missing
            except (OSError, json.JSONDecodeError):
                continue

    risk_hints: list[str] = []
    date_now_hits = 0
    local_token_hits = 0
    for f in files:
        if f.suffix.lower() not in CODE_EXTS or f.stat().st_size > 512_000:
            continue
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if re.search(r"\bDate\.now\s*\(", text):
            date_now_hits += 1
        if re.search(r"localStorage\.setItem\s*\([^)]*(token|auth|jwt|session)", text, re.IGNORECASE):
            local_token_hits += 1
    if date_now_hits:
        risk_hints.append(f"Date.now() detected in {date_now_hits} file(s) — verify UTC server time for timers/rewards")
    if local_token_hits:
        risk_hints.append(f"Auth token in localStorage detected in {local_token_hits} file(s) — prefer HttpOnly cookies")

    # Recommend module profile.
    if "blood-engine" in signals:
        profile = "indie-blood"
    elif "sql-db" in signals and "node-js" in signals:
        profile = "web-rpg"
    elif "docker" in signals and ("rust" in signals or "unreal" in signals):
        profile = "aa-multiplayer"
    elif "unreal" in signals or "unity" in signals:
        profile = "aa"
    else:
        profile = "indie"

    # Recommend entry gate.
    if not has_brief and not has_mood:
        entry_gate = "G1" if media_count == 0 else "G2"
    elif not has_art_bible:
        entry_gate = "G3"
    elif not has_tests:
        entry_gate = "G4"
    elif unhumanized_locales:
        entry_gate = "G5"
    else:
        entry_gate = "G6"

    return {
        "repo": root.name,
        "totalFiles": len(files),
        "stackSignals": signals,
        "artifacts": {
            "gameBrief": has_brief,
            "moodDossier": has_mood,
            "artBible": has_art_bible,
            "provenanceLedger": has_ledger,
            "ciWorkflow": has_ci,
            "tests": has_tests,
        },
        "mediaAssetCount": media_count,
        "unknownLegacyRisk": media_count > 0 and not has_ledger,
        "unhumanizedLocaleKeys": unhumanized_locales,
        "riskHints": risk_hints,
        "recommendedProfile": profile,
        "recommendedEntryGate": entry_gate,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan an existing game repo for Gate G0 baseline audit.")
    parser.add_argument("target", help="Path to the game repository to inspect")
    parser.add_argument("--out", default="", help="Optional JSON output file path")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        raise SystemExit(f"ERROR: directory not found: {target}")

    report = scan(target)
    payload = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload + "\n", encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
