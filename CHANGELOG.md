# Changelog

Wszystkie istotne zmiany w repozytorium `game-studio-skills`.

## [1.0.0] - 2026-12-29

### Dodane
- Pełna architektura studia gier: **31 wyspecjalizowanych skilli** (pracowników) w **9 działach** (`ORG_CHART.md`) i **6 twardych bramek Stage Gate** (`PIPELINE.md`).
- Migracja i konsolidacja SSOT z `empios/blood-engine`: `game-ui-designer` i `anti-ai-slop-design` wraz z jawnym kontraktem arbitrażowym (*diegetyczne UI gry* vs *chrome portalu/launchera*).
- Hybrydowy 2-etapowy pipeline graficzny: `concept-gen-subscription` (subskrypcja chmurowa, np. Nano Banana / Pro / 2 / 3) → `comfyui-local-pipeline` (lokalne ComfyUI API `workflow_api.json`).
- Obowiązkowe makiety przed implementacją: `ui-wireframe-mockup`, `level-designer` (greybox 2D), `blender-3d-mockup` (skrypty `bpy`, rendery clay/sylwetka/turntable).
- Obowiązkowa bramka redakcyjna języka polskiego `polish-editor-humanizer` integrująca zasady `empios/humanizer-polish`.
- 3 opcjonalne pakiety kontekstowe w `packs/`: `engines/blood-engine`, `genres/deckbuilder-roguelite`, `genres/topdown-survival-horror`.
- 13 deterministycznych skryptów narzędziowych Python (`scripts/` + `skills/*/scripts/`, w tym przeniesiony `generate-ui-assets.py`) + CI (`validate-skills.yml`) + szablony w `templates/`.
