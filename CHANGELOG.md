# Changelog

Wszystkie istotne zmiany w repozytorium `game-studio-skills`.

## [1.1.0] - 2026-12-29

### Dodane
- **Dział 2 — Klimat i Tożsamość Gatunkowa (3 nowe role):** `genre-mood-director` (+ `references/genre-mood-matrix.md` z anty-kliszami dla 8 gatunków), `color-script-and-lighting-mood`, `audio-and-pacing-mood-curator`.
- **Dział 3 — Dział 2D (3 nowe role + przeniesiony `sprite-and-atlas-engineer`):** `mockup-2d-artist` (obowiązkowe makiety 2D / *scale lineup* / sylwetki przed G2), `environment-and-tilemap-2d-artist` (+ `scripts/check_tile_seam.py`), `character-and-animation-2d-artist`.
- Rozszerzenie `ORG_CHART.md` (37 pracowników w 11 działach), `PIPELINE.md` (bramki G1–G4), `routing-table.md` oraz `smoke_test_tools.py`.

## [1.0.0] - 2026-12-29

### Dodane
- Pełna architektura studia gier: **31 wyspecjalizowanych skilli** (pracowników) w **9 działach** (`ORG_CHART.md`) i **6 twardych bramek Stage Gate** (`PIPELINE.md`).
- Migracja i konsolidacja SSOT z `empios/blood-engine`: `game-ui-designer` i `anti-ai-slop-design` wraz z jawnym kontraktem arbitrażowym (*diegetyczne UI gry* vs *chrome portalu/launchera*).
- Hybrydowy 2-etapowy pipeline graficzny: `concept-gen-subscription` (subskrypcja chmurowa, np. Nano Banana / Pro / 2 / 3) → `comfyui-local-pipeline` (lokalne ComfyUI API `workflow_api.json`).
- Obowiązkowe makiety przed implementacją: `ui-wireframe-mockup`, `level-designer` (greybox 2D), `blender-3d-mockup` (skrypty `bpy`, rendery clay/sylwetka/turntable).
- Obowiązkowa bramka redakcyjna języka polskiego `polish-editor-humanizer` integrująca zasady `empios/humanizer-polish`.
- 3 opcjonalne pakiety kontekstowe w `packs/`: `engines/blood-engine`, `genres/deckbuilder-roguelite`, `genres/topdown-survival-horror`.
- 13 deterministycznych skryptów narzędziowych Python (`scripts/` + `skills/*/scripts/`, w tym przeniesiony `generate-ui-assets.py`) + CI (`validate-skills.yml`) + szablony w `templates/`.
