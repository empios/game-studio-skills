# game-studio-skills

Kompletny system **40 wyspecjalizowanych skilli** działających jak pracownicy prawdziwego studia gier (11 działów) — z twardymi bramkami międzyfazowymi (*Stage Gates*), kontraktami przekazywania pracy (*Handoff IN/OUT*), walidacją CI i deterministycznymi skryptami.

Repozytorium stanowi **jedyne źródło prawdy (*Single Source of Truth*)** dla skilli studia gier w ekosystemie `empios` (w tym [`blood-engine`](https://github.com/empios/blood-engine)), bez dryfu między lokalnymi kopiami a repozytoriami gier.

## Najważniejsze zasady studia

1. **Jedna czynność = jeden pracownik (skill):** 40 niezależnych ról w 11 działach zamiast jednego przeładowanego promptu. `studio-producer` ładuje tylko 1–3 role potrzebne w bieżącym kroku (zero *Context Storm*).
2. **Najpierw klimat do gatunku, bez klisz (*Mood Dossier*):** `genre-mood-director`, `color-script-and-lighting-mood` i `audio-and-pacing-mood-curator` dobierają świeży klimat, paletę i profil dźwiękowy do gatunku przed jakimikolwiek makietami i artem.
3. **Najpierw makiety, potem implementacja (*Mockup Gate*):**
   - Design → 1-stronicowy `game-brief.md` i symulacja matematyczna przed kodem.
   - Poziomy → greybox/whitebox z metrykami i testem łączności BFS przed dekoracją.
   - **2D → obowiązkowe makiety kadru `1280×720`, *scale lineup* i sylwetki** (`mockup-2d-artist`) przed generacją/tilesetem/animacją.
   - UI → wireframe/makieta klikalna (`1280×720` i `1280×800`) przed CSS/Canvas.
   - **3D → obowiązkowa makieta w Blenderze** (`clay` + sylwetka + `turntable` w metrach przez skrypty `bpy`) przed retopo, UV i wypalaniem map.
4. **Hybrydowy pipeline graficzny:**
   - **Etap 1 (subskrypcja, np. Nano Banana / Pro / 2 / 3):** eksploracja kierunku, *moodboard*, *key art*, *turnaroundy* i zatwierdzona klatka wzorcowa (*anchor frame*).
   - **Etap 2 (lokalne ComfyUI):** masowa produkcja wariantów, *inpainting*, ControlNet/IP-Adapter, LoRA stylu, tekstury *tileable* i *upscale* przez API `workflow_api.json` z blokadą seeda.
5. **Dopracowane UI bez AI-slopu:** `anti-ai-slop-design` odpowiada za czystą warstwę *chrome* (launchery, portale, ustawienia, strony), a `game-ui-designer` za diegetyczne wnętrze gry (HUD, karty, 9-slice, motywy). Obie role podlegają bramce wizualnej i `game-accessibility-auditor`.
6. **Każdy polski tekst przechodzi przez `humanizer-polish`:** obowiązkowa bramka `polish-editor-humanizer` (integrująca zasady [`empios/humanizer-polish`](https://github.com/empios/humanizer-polish)) dla UI, kart, dialogów, tutoriali, stron Steam/itch i devlogów — przy 100% ochronie liczb i terminów mechaniki.
7. **Pełna rozliczalność (Provenance & Compliance 2026):** rejestr pochodzenia każdego assetu (`provenance-ledger.json`), szkic Steamworks AI Disclosure (01.2026), self-check PEGI 2026 (karty/loot-boxy `16+`, FOMO `12+`, daily quests z karą `12+`) i RODO/GDPR.

## Jak działa przepływ pracy

```text
0. Brief & Klimat         game-director-brief -> genre-mood-director
                          -> color-script-and-lighting-mood + audio-and-pacing-mood-curator
                          -> scope-and-change-controller
         │
         ▼  [G1: Concept & Mood Gate]
1. Specy & Makiety        systems-designer + economy-balancer + level-designer (greybox 2D)
                          mockup-2d-artist (kadry 2D/sylwetki)
                          blender-3d-mockup (greybox 3D w Blenderze)
                          ui-wireframe-mockup (makiety UI)
         │
         ▼  [G2: Mockup / Blockout Gate — bez zgody brak implementacji!]
2. Art & Pipeline 2-etap. art-director -> concept-gen-subscription (Nano Banana)
                          -> comfyui-local-pipeline (ComfyUI lokalne)
                          -> Dział 2D/2.5D (tilemap + animacja + sprite_tools + sprite-25d) / blender-3d-production + animation-and-rigging-artist
                          -> asset-provenance-archivist
         │
         ▼  [G3: Anchor Art Gate]
3. Implementacja & UI     engine-architect + gameplay-engineer + game-ai-engineer
                          save-input-and-perf-engineer
                          game-ui-designer (HUD) + anti-ai-slop-design (chrome)
         │
         ▼  [G4: Vertical Slice Gate]
4. Feel, Audio, PL/EN     game-feel-and-juice + procedural-audio-and-sfx + vfx-and-shader-artist
                          narrative-writer + localization-manager -> polish-editor-humanizer / english-editor-humanizer
         │
         ▼  [G5: Content & PL-Edit Lock Gate]
5. QA, Release & Legal    qa-formal-and-soak-tester + playtest-visual-reviewer
                          game-accessibility-auditor + compliance-and-rating-officer
                          release-and-trailer-producer
         │
         ▼  [G6: Gold / Ship Gate]
```

Szczegółowy schemat organizacyjny: [`ORG_CHART.md`](ORG_CHART.md) · Bramki fazowe: [`PIPELINE.md`](PIPELINE.md).

## Struktura repozytorium

```text
game-studio-skills/
├── ORG_CHART.md                         # 40 pracowników w 11 działach (Handoff IN/OUT)
├── PIPELINE.md                          # 7 faz produkcji i 6 twardych bramek Stage Gate
├── AGENTS.md                            # konwencje autorstwa i utrzymania skilli
├── scripts/
│   ├── validate_skills.py               # walidator CI: YAML, limity linii, linki, Negative Space
│   └── sync_to_project.py               # syndykacja skilli/pakietów do repozytoriów gier + SHA-256
├── templates/                           # gotowe szablony artefaktów studia (brief, GDD, gate, bug)
├── skills/                              # 40 skilli bazowych (każdy <= 500 linii!)
└── packs/                               # ładowane WYŁĄCZNIE per projekt (bez Context Storm!)
    ├── engines/blood-engine/
    └── genres/{deckbuilder-roguelite,topdown-survival-horror}/
```

## Szybki start i walidacja

```sh
# 1. Walidacja wszystkich skilli, pakietów, linków i składni skryptów Python
python3 scripts/validate_skills.py

# 2. Podgląd syndykacji do projektu gry (np. blood-engine) — tryb dry-run
python3 scripts/sync_to_project.py \
  --target ../blood-engine/skills \
  --skills studio-producer,game-ui-designer,anti-ai-slop-design,engine-architect,qa-formal-and-soak-tester \
  --packs engines/blood-engine \
  --dry-run

# 3. Uruchomienie bez --dry-run (zapisuje też manifest SHA-256 wykrywający dryf)
python3 scripts/sync_to_project.py \
  --target ../blood-engine/skills \
  --skills game-ui-designer,anti-ai-slop-design \
  --check
```

## Instalacja w agentach

- **Claude Code (plugin):**
  ```text
  /plugin marketplace add empios/game-studio-skills
  /plugin install game-studio-skills@game-studio-skills
  ```
- **Skills CLI / Codex / Cursor / Antigravity:** kopiuj lub linkuj **wyłącznie katalogi potrzebnych skilli** (`skills/<slug>/`) albo użyj `scripts/sync_to_project.py`. Pakiety z `packs/` instaluj tylko w repozytorium projektu, który z nich korzysta.

## Licencja

[MIT](LICENSE) © 2026 Paweł Włodarczyk (`empios`).
