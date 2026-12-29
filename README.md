# game-studio-skills

Kompletny system **47 wyspecjalizowanych skilli** (zamknięty **Moduł 1: `indie`** w **11 działach**, **2 wejścia startowe: `G0` przejęcie gry / `G1` nowa gra**) oraz **23 skille pakietowe** podzielone na **Moduł 2: `AA` (7)**, **Moduł 3: `AAA` (7)**, **`multiplayer` (4)**, **`web-games` / *via WWW* (2)** oraz pakiety silników/gatunków (3) — z twardymi bramkami (*Stage Gates*), kontraktami (*Handoff IN/OUT*), walidacją CI i skryptami.

Repozytorium stanowi **jedyne źródło prawdy (*Single Source of Truth*)** dla skilli studia gier w ekosystemie `empios` (w tym [`blood-engine`](https://github.com/empios/blood-engine)), bez dryfu między lokalnymi kopiami a repozytoriami gier.

## Najważniejsze zasady studia

1. **Jedna czynność = jeden pracownik (skill):** 47 niezależnych ról w 11 działach (`indie` / `indie-core`) + osobne paczki `packs/aa/` (7 ról), `packs/aaa/` (7 ról) i `packs/multiplayer/` (4 role). `studio-producer` ładuje tylko 1–3 role potrzebne w bieżącym kroku (zero *Context Storm*).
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
6. **Obowiązkowa redakcja PL i EN bez AI-slopu:** każdy polski tekst przechodzi przez `polish-editor-humanizer` ([`empios/humanizer-polish`](https://github.com/empios/humanizer-polish)), a każdy angielski przez `english-editor-humanizer` ([`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2) — dla UI, kart, dialogów, tutoriali, stron Steam/itch i devlogów, przy `100%` ochronie liczb, placeholderów i terminów mechaniki.
7. **Pełna rozliczalność (Provenance & Compliance 2026):** rejestr pochodzenia każdego assetu (`provenance-ledger.json`), szkic Steamworks AI Disclosure (01.2026), self-check PEGI 2026 (karty/loot-boxy `16+`, FOMO `12+`, daily quests z karą `12+`) i RODO/GDPR.

## Dwa wejścia do studia

1. **Wejście 1 — Przejmujemy grę w trakcie tworzenia (`Takeover / Brownfield`):**
   `studio-producer` → **`takeover-and-baseline-auditor`** (**bramka `G0`**, szablon [`templates/takeover-audit.md`](templates/takeover-audit.md)) → punkt powrotu (`git tag`), *smoke-launch*, *reverse brief* As-Is, decyzja `KEEP / REFACTOR / REPLACE / CUT`, lista `UNKNOWN_LEGACY` → **doskok do właściwej bramki `G1–G6`** (bez przepisywania od zera!).
2. **Wejście 2 — Tworzymy grę od nowa (`Greenfield`):**
   `studio-producer` → `game-director-brief` + `genre-mood-director` → pełny przepływ **`G1 → G2 → G3 → G4 → G5 → G6`**.

## Jak działa przepływ pracy

```text
[WEJŚCIE 1: TAKEOVER]     takeover-and-baseline-auditor [G0] -> doskok do G1..G6
                                   │
[WEJŚCIE 2: OD ZERA]      game-director-brief -> genre-mood-director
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
                          -> marketing-and-capsule-artist (Coming Soon!) + asset-provenance-archivist
         │
         ▼  [G3: Anchor Art Gate]
3. Implementacja & UI     engine-architect + gameplay-engineer + game-ai-engineer
                          save-input-and-perf-engineer + build-and-devops-engineer (CI/CD)
                          game-ui-designer (HUD) + anti-ai-slop-design (chrome)
                          telemetry-and-postlaunch-analyst (RODO schema)
         │
         ▼  [G4: Vertical Slice Gate]
4. Feel, Audio, PL/EN     game-feel-and-juice + procedural-audio-and-sfx + music-composer-and-middleware + vfx-and-shader-artist
                          narrative-writer + narrative-writer-en + localization-manager -> polish-editor-humanizer / english-editor-humanizer (offline v5.0.2)
         │
         ▼  [G5: Content & PL/EN-Edit Lock Gate]
5. QA, Release & Legal    qa-formal-and-soak-tester + playtest-visual-reviewer
                          game-accessibility-auditor + compliance-and-rating-officer
                          release-and-trailer-producer + community-pr-and-creator-manager
                          telemetry-and-postlaunch-analyst (Day-1/Week-1 hotfix)
         │
         ▼  [G6: Gold / Ship Gate]
```

Szczegółowy schemat organizacyjny: [`ORG_CHART.md`](ORG_CHART.md) · Bramki fazowe: [`PIPELINE.md`](PIPELINE.md).

## Struktura repozytorium

```text
game-studio-skills/
├── ORG_CHART.md                         # 47 ról Indie (11 działów) + 23 role pakietowe
├── PIPELINE.md                          # 2 wejścia (G0 / G1) i bramki Stage Gate G0-G6
├── profiles.json                        # indie, indie-blood, web-rpg, multiplayer, aa, aa-multiplayer, aaa
├── AGENTS.md                            # konwencje autorstwa i utrzymania skilli
├── scripts/
│   ├── validate_skills.py               # walidator CI: YAML, limity linii, linki, Negative Space
│   └── sync_to_project.py               # syndykacja profili/skilli/pakietów do gier + SHA-256
├── templates/                           # szablony: takeover-audit (G0), game-brief (G1), GDD, gate, bug
├── skills/                              # Moduł 1 — Indie (47 skilli, każdy <= 500 linii!)
└── packs/                               # ładowane per skala/projekt (bez Context Storm!)
    ├── engines/blood-engine/            # 1 pakiet silnika
    ├── genres/{deckbuilder-roguelite,topdown-survival-horror}/  # 2 pakiety gatunkowe
    ├── web-games/                       # 2 role gier via WWW / sfgame-like
    ├── multiplayer/                     # 4 osobne role sieciowe (netcode, backend, anti-cheat, net-QA)
    ├── aa/                              # Moduł 2 — AA (7 osobnych ról)
    └── aaa/                             # Moduł 3 — AAA (7 osobnych ról)
```

## Szybki start i walidacja

```sh
# 1. Walidacja wszystkich skilli, pakietów, linków i składni skryptów Python
python3 scripts/validate_skills.py

# 2. Podgląd syndykacji paczek (Indie / Via WWW / Multiplayer / AA / AAA)
python3 scripts/sync_to_project.py --target ../my-indie-game/skills --profile indie --dry-run         # 47
python3 scripts/sync_to_project.py --target ../my-sfgame/skills     --profile web-rpg --dry-run       # 49
python3 scripts/sync_to_project.py --target ../my-coop-game/skills  --profile multiplayer --dry-run   # 51
python3 scripts/sync_to_project.py --target ../my-aa-game/skills    --profile aa --dry-run            # 54
python3 scripts/sync_to_project.py --target ../my-aaa-game/skills   --profile aaa --dry-run           # 65

# 3. Wybrane role (np. blood-engine) i weryfikacja dryfu SHA-256
python3 scripts/sync_to_project.py \
  --target ../blood-engine/skills \
  --skills studio-producer,game-ui-designer,anti-ai-slop-design,engine-architect,qa-formal-and-soak-tester \
  --packs engines/blood-engine \
  --dry-run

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
