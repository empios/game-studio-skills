#!/usr/bin/env python3
"""Validate all SKILL.md files and skill structure across skills/ and packs/."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1536
MAX_LINES = 500
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, "missing opening YAML frontmatter '---'"
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, "missing closing YAML frontmatter '---'"
    block = text[4:end]
    meta: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in block.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and current_key:
            meta[current_key] = (meta[current_key] + " " + line.strip()).strip()
            continue
        if ":" not in line:
            return {}, f"invalid YAML line: {line!r}"
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        meta[key] = val
        current_key = key
    return meta, ""


def find_skill_files() -> list[Path]:
    files: list[Path] = []
    skills_dir = ROOT / "skills"
    if skills_dir.exists():
        files.extend(sorted(skills_dir.glob("*/SKILL.md")))
    packs_dir = ROOT / "packs"
    if packs_dir.exists():
        files.extend(sorted(packs_dir.glob("*/*/SKILL.md")))
    return files


def validate_file(skill_md: Path, seen_names: dict[str, Path], require_studio_sections: bool) -> list[str]:
    errors: list[str] = []
    rel = skill_md.relative_to(ROOT)
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()

    if len(lines) > MAX_LINES:
        errors.append(f"{rel}: {len(lines)} lines exceeds max {MAX_LINES}")

    meta, err = parse_frontmatter(text)
    if err:
        return [f"{rel}: {err}"]

    name = meta.get("name", "")
    desc = meta.get("description", "")
    dir_name = skill_md.parent.name

    if not name:
        errors.append(f"{rel}: missing 'name'")
    else:
        if len(name) > MAX_NAME_LEN or not NAME_RE.match(name):
            errors.append(f"{rel}: invalid name {name!r} (kebab-case <= {MAX_NAME_LEN})")
        if name != dir_name:
            errors.append(f"{rel}: frontmatter name {name!r} != directory name {dir_name!r}")
        if name in seen_names:
            errors.append(f"{rel}: duplicate skill name {name!r} (already in {seen_names[name].relative_to(ROOT)})")
        else:
            seen_names[name] = skill_md

    if not desc:
        errors.append(f"{rel}: missing 'description'")
    elif len(desc) > MAX_DESC_LEN:
        errors.append(f"{rel}: description length {len(desc)} exceeds {MAX_DESC_LEN} chars")

    if require_studio_sections:
        lower = text.lower()
        for label, tokens in [
            ("Negative Space / Nie robi", ("nie robi", "negative space")),
            ("Handoff / Wejście / Wyjście", ("handoff", "wejście", "wyjście")),
            ("DoD / Bramka / Check-lista", ("check-lista", "bramka", "dod", "gate")),
        ]:
            if not any(tok in lower for tok in tokens):
                errors.append(f"{rel}: missing required studio section: {label}")

    # Verify relative markdown links stay valid and inside repository.
    for match in LINK_RE.finditer(text):
        href = match.group(1).strip()
        if href.startswith(("http://", "https://", "mailto:", "#", "file://")):
            continue
        href_path = href.split("#", 1)[0]
        if not href_path:
            continue
        target = (skill_md.parent / href_path).resolve()
        if not target.exists():
            errors.append(f"{rel}: broken relative link {href!r}")
        elif not str(target).startswith(str(ROOT.resolve())):
            errors.append(f"{rel}: relative link escapes repo root: {href!r}")

    # Verify inline backticked references/ or scripts/ paths inside the skill folder exist.
    for match in re.finditer(r"`((?:references|scripts)/[A-Za-z0-9._/-]+)`", text):
        ref_rel = match.group(1)
        if "*" in ref_rel or "<" in ref_rel:
            continue
        local_target = skill_md.parent / ref_rel
        root_target = ROOT / ref_rel
        if not local_target.exists() and not root_target.exists():
            errors.append(f"{rel}: referenced file missing: {ref_rel}")

    return errors


def main() -> int:
    skill_files = find_skill_files()
    if not skill_files:
        print("ERROR: no SKILL.md files found", file=sys.stderr)
        return 1

    seen_names: dict[str, Path] = {}
    all_errors: list[str] = []
    for path in skill_files:
        is_pack = "packs" in path.relative_to(ROOT).parts
        all_errors.extend(validate_file(path, seen_names, require_studio_sections=not is_pack))

    # Also validate links in top-level docs.
    for doc_name in ("README.md", "ORG_CHART.md", "PIPELINE.md", "AGENTS.md"):
        doc = ROOT / doc_name
        if not doc.exists():
            all_errors.append(f"missing top-level doc: {doc_name}")
            continue
        for match in LINK_RE.finditer(doc.read_text(encoding="utf-8")):
            href = match.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (doc.parent / href.split("#", 1)[0]).resolve()
            if not target.exists():
                all_errors.append(f"{doc_name}: broken link {href!r}")

    if all_errors:
        print(f"VALIDATION FAILED ({len(all_errors)} errors):", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    core_count = sum(1 for p in skill_files if p.relative_to(ROOT).parts[0] == "skills")
    pack_count = len(skill_files) - core_count
    print(f"OK: validated {core_count} core studio skills + {pack_count} contextual packs ({len(skill_files)} total), 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
