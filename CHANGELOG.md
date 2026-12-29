# Changelog

Wszystkie istotne zmiany w repozytorium `game-studio-skills`.

## [1.3.0] - 2026-12-29

### Dodane (automatyczne skrypty QA warstwy graficznej)
- **`skills/sprite-and-atlas-engineer/scripts/pixel_snap.py`:** auto-detekcja siatki `pixel-size` i przesunięcia fazy `(ox, oy)`, redukcja mikseli głosowaniem dominującego koloru do czystej siatki `1×`, opcjonalne czyszczenie sierotek (`--unfaker`), kwantyzacja **OKLab** (`--palette`) oraz ścisłe całkowite powiększanie `NEAREST` (`--upscale`).
- **`skills/sprite-and-atlas-engineer/scripts/check_palette_ramps.py`:** walidator rozłącznych ramp materiałowych (wykrywa współdzielone kolory między materiałami i niemonotoniczną luminancję) oraz opcjonalny test zgodności sprite'a (`--image`, `0` pikseli spoza palety).
- **`skills/playtest-visual-reviewer/scripts/check_saturation_as_drawn.py`:** audyt zrzutów ekranu z silnika po oświetleniu (*as drawn*): średnie i `p95` nasycenie HSV, udział przesyconych pikseli, przepalona biel (`clipped`), opcjonalny test żółtego zafarbu (`--max-warm-bias`) oraz mapa cieplna diagnostyczna (`--heatmap-out`).
- Rozszerzenie `scripts/smoke_test_tools.py` (testy #11–#13: przypadki `PASS` i `FAIL`) oraz integracja w `sprite-and-atlas-engineer`, `playtest-visual-reviewer` i `anti-kitbash-rulings.md`.

## [1.2.0] - 2026-12-29

### Dodane i ulepszone (warstwa graficzna anty-slop z `r/aigamedev`)
- **`art-director` (+ `references/anti-kitbash-rulings.md`) & `templates/art-bible.md`:** wybór z 3 kierunków, *one surface language*, *planned vs grown*, 3 skale detalu, *tied loose ends*, wspólny *color grade*, pomiar nasycenia *as drawn*, `Today | Halfway | Full`, ranking `fits/borderline/misfit` po częstotliwości ekranowej oraz dziennik `Kept as they are` + datowane `Rulings`.
- **`concept-gen-subscription` & `comfyui-local-pipeline`:** przewaga alpha BG w Nano Banana 3, neutralny balans bieli (zero „piss filter”), arkusze `0°/90°`, buforowanie *latent/conditioning*, `Elzean/comfyui-inkwell-io` (`2×2` / 9-slice), `GameAssetStudio`/`Wan 2.2` (Apache 2.0), `BiRefNet`, 8-klatkowe flipbooki VFX na magencie oraz **blokada regionalna `MiniMax H3` (UE/PL)**.
- **`environment-and-tilemap-2d-artist`, `character-and-animation-2d-artist`, `sprite-and-atlas-engineer`:** ślady aktywności i brak okręgów z kodu, tabele bitów, *ghost strips*/łuki/`foot slide < 3 mm`, ekwipunek modularny / 3D-to-2D, `spritefusion-pixel-snapper` / *unfaker*, rozłączne rampy paletowe z 2D PBR i wypalanie *clipping alpha* przed kwantyzacją.
- **`blender-3d-mockup` & `blender-3d-production`:** widok bez obrysu (wykrywa szpary), `>= 3` pętle krawędzi na każdym stawie przed riggingiem, *look-dev pass* przeciw `roughness = 1.0`, `wrong-nebula/hypbr` (MIT/Apache 2.0 vs blokada `apple-amlr`).
- **`ui-wireframe-mockup`, `game-ui-designer`, `vfx-and-shader-artist`, `playtest-visual-reviewer`, `release-and-trailer-producer`:** reguła 4 mockupów UI, *„draw UI like a sprite”*, zakaz ścian fioletowego tekstu i tanich hintów, audyt VFX w `0.4×`, testy noc/pogoda/stany + *golden captures*, trailer z `3000` headless seedów (`-14 LUFS`).
- **`asset-provenance-archivist` & `compliance-and-rating-officer`:** tabela pułapek free-tier (Recraft/Suno/AIVA/Luma/Cascadeur/Midjourney), blokady `MiniMax H3` (UE/PL) i `apple-amlr`, oraz bezwzględne uczciwe Steamworks AI Disclosure.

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
