#!/usr/bin/env python3
"""Run deterministic contract checks for evals/studio-eval-cases.json.

Verifies that:
1. Every expected skill slug exists in skills/ or packs/.
2. Required rule anchors (mustContain) remain intact across SKILL.md and references/.
3. Retired/forbidden patterns (mustNotContain) never regress.
4. Every profile in profiles.json resolves to existing skill/pack directories.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def known_skill_slugs() -> set[str]:
    slugs: set[str] = set()
    for p in list((ROOT / "skills").glob("*/SKILL.md")) + list((ROOT / "packs").glob("*/*/SKILL.md")):
        slugs.add(p.parent.name)
    return slugs


def main() -> int:
    eval_path = ROOT / "evals" / "studio-eval-cases.json"
    data = json.loads(eval_path.read_text(encoding="utf-8"))
    cases = data.get("cases", [])
    if not cases:
        print("ERROR: no eval cases found", file=sys.stderr)
        return 1

    slugs = known_skill_slugs()
    errors: list[str] = []

    for case in cases:
        cid = case["id"]
        for slug in case.get("expectedSkills", []):
            if slug not in slugs:
                errors.append(f"[{cid}] unknown expectedSkill: {slug}")

        for rel_file, tokens in case.get("mustContain", {}).items():
            target = ROOT / rel_file
            if not target.is_file():
                errors.append(f"[{cid}] missing file: {rel_file}")
                continue
            text_lower = target.read_text(encoding="utf-8").lower()
            for tok in tokens:
                if tok.lower() not in text_lower:
                    errors.append(f"[{cid}] {rel_file} missing required anchor: {tok!r}")

        for rel_file, tokens in case.get("mustNotContain", {}).items():
            target = ROOT / rel_file
            if not target.is_file():
                errors.append(f"[{cid}] missing file: {rel_file}")
                continue
            text_lower = target.read_text(encoding="utf-8").lower()
            for tok in tokens:
                if tok.lower() in text_lower:
                    errors.append(f"[{cid}] {rel_file} contains forbidden pattern: {tok!r}")

    # Verify profiles.json integrity and zero duplicate pack entries per profile.
    profiles = json.loads((ROOT / "profiles.json").read_text(encoding="utf-8")).get("profiles", {})
    for pname, pdef in profiles.items():
        packs = pdef.get("packs", [])
        if len(packs) != len(set(packs)):
            errors.append(f"[profile:{pname}] duplicate entries in packs")
        for pack in packs:
            if not (ROOT / "packs" / pack / "SKILL.md").is_file():
                errors.append(f"[profile:{pname}] missing pack: packs/{pack}/SKILL.md")

    if errors:
        print(f"EVALS FAILED ({len(errors)} errors):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: passed {len(cases)} studio contract eval cases and {len(profiles)} profiles.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
