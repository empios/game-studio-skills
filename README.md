# game-studio-skills

[![Validate Skills](https://github.com/empios/game-studio-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/empios/game-studio-skills/actions/workflows/validate-skills.yml)
[![Version](https://img.shields.io/badge/version-2.2.0-2563eb)](CHANGELOG.md)
[![Skills](https://img.shields.io/badge/skills-73%20(47%20core%20%2B%2026%20packs)-059669)](#english)
[![License: MIT](https://img.shields.io/badge/license-MIT-64748b)](LICENSE)

**English · Polski** — [`[English]`](#english) | [`[Polski]`](#polski)

---

<a id="english"></a>

## English

A modular set of **73 Agent Skills** organized like a real game studio: **47 core roles** across 11 departments plus **26 optional pack skills**, with two default engine tracks:

- **Indie → `Godot 4.x`** (`packs/engines/godot-4`, MIT, `4.6–4.8+`: Jolt default, `TileMapLayer`, HDR/`wasm64`, `GUT`/`GdUnit4`)
- **AA & AAA → `Unreal Engine 5.x`** (`packs/engines/unreal-engine-5`, `5.8`: `Substrate`, `MegaLights`, `Lumen Lite`, `GAS`, `CommonUI`, `World Partition`, `PSO Precaching`, `RunUAT`)

Each skill owns one job, declares explicit `Handoff IN / Handoff OUT` contracts, states what it refuses to do (*negative space*), and sits behind **stage gates `G0–G6`**. `studio-producer` loads only 1–3 skills per step to keep context tight.

### Two Studio Entry Flows

1. **Entry 1 — Taking over an existing game (`Takeover / Brownfield`, Gate `G0`):**
   `studio-producer` → `takeover-and-baseline-auditor` ([`templates/takeover-audit.md`](templates/takeover-audit.md) + read-only `scripts/scan_takeover.py`) tags a restore point, smoke-launches the build, maps `G1–G6` (`PASS / PARTIAL / MISSING / WAIVED_LEGACY`), marks modules `KEEP / REFACTOR / REPLACE / CUT`, flags unverified assets as `UNKNOWN_LEGACY`, queues unedited PL/EN copy, and jumps straight to the right gate instead of rewriting from scratch.
2. **Entry 2 — Starting from scratch (`Greenfield`, Gate `G1`):**
   `studio-producer` → `game-director-brief` ([`templates/game-brief.md`](templates/game-brief.md)) + `genre-mood-director` → `G1 → G2 → G3 → G4 → G5 → G6`.

### Core Rules

- **One job per skill:** 47 core roles in 11 departments (`skills/`); engine, scope, multiplayer, web-game, mobile, and genre packs live in `packs/`.
- **Genre mood before art:** `genre-mood-director`, `color-script-and-lighting-mood`, and `audio-and-pacing-mood-curator` lock tone, palette, and sound direction before mockups.
- **Mockups before code (`G2`):** 1-page brief and balance sim first; BFS-tested 2D greybox levels; 2D frame mockups, scale lineup, and silhouettes (`mockup-2d-artist`); clickable UI wireframes (`1280×720` and `1280×800`); Blender clay blockouts, silhouettes, and turntables via `bpy` (`blender-3d-mockup`) before retopo, UV, or baking.
- **Two-stage art flow (`G3`):** Stage 1 uses a cloud subscription (e.g. Nano Banana / Pro / 2 / 3) for moodboards, turnarounds, and one approved anchor frame. Stage 2 runs local ComfyUI (`workflow_api.json` with locked seeds) for batches, inpainting, ControlNet/IP-Adapter, tileable textures, and upscaling.
- **UI split:** `anti-ai-slop-design` governs chrome (launchers, portals, settings, marketing pages); `game-ui-designer` governs diegetic in-game UI (`Godot Control/Theme`, `UE5 CommonUI/UMG`, Canvas, 9-slice). Both pass `game-accessibility-auditor` (incl. **EAA** Directive (EU) 2019/882, since `2025-06-28`).
- **Mandatory PL & EN editing (`G5`, both vendored offline):** Every player-facing Polish line goes through `polish-editor-humanizer` ([`empios/humanizer-polish`](https://github.com/empios/humanizer-polish) v1.6.0, MIT); every English line goes through `english-editor-humanizer` ([`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2, MIT, © 2025 Siqi Chen). Numbers, placeholders, and mechanics stay untouched.
- **Provenance & late-2026 compliance:** Every asset is logged in `provenance-ledger.json` (blocking non-commercial free tiers and `MiniMax H3` / `apple-amlr` traps), with checks for **Steamworks AI Disclosure**, **PEGI 2026**, **EU AI Act Art. 50** (since `2026-08-02`), **EU CPC virtual currencies** (enforcement since `2026-09-30`), **Poland KSeF** (`2027-01-01`) / **VAT OSS**, **EAA**, and **GDPR/RODO**.

### Pipeline Overview

```text
[ENTRY 1: TAKEOVER]   scan_takeover.py + takeover-and-baseline-auditor [G0] -> jump to G1..G6
                               │
[ENTRY 2: GREENFIELD] game-director-brief -> genre-mood-director
                      -> color-script-and-lighting-mood + audio-and-pacing-mood-curator
                      -> scope-and-change-controller
        ▼  [G1: Concept & Mood Gate]
1. Specs & Mockups    systems-designer + economy-balancer + level-designer (2D greybox)
                      mockup-2d-artist + blender-3d-mockup + ui-wireframe-mockup
        ▼  [G2: Mockup / Blockout Gate]
2. Two-Stage Art      art-director -> concept-gen-subscription (Nano Banana)
                      -> comfyui-local-pipeline (local ComfyUI)
                      -> 2D/2.5D dept / blender-3d-production + animation-and-rigging-artist
                      -> marketing-and-capsule-artist + asset-provenance-archivist
        ▼  [G3: Anchor Art Gate]
3. Code, UI & Ops     engine-architect + gameplay-engineer + game-ai-engineer (Godot 4 / UE5)
                      save-input-and-perf-engineer + build-and-devops-engineer
                      game-ui-designer + anti-ai-slop-design + telemetry-and-postlaunch-analyst
        ▼  [G4: Vertical Slice Gate]
4. Feel, Audio, Copy  game-feel-and-juice + procedural-audio-and-sfx + music-composer-and-middleware
                      vfx-and-shader-artist + narrative-writer / narrative-writer-en
                      localization-manager -> polish-editor-humanizer / english-editor-humanizer
        ▼  [G5: Content & PL/EN-Edit Lock Gate]
5. QA, Ship & Legal   qa-formal-and-soak-tester + playtest-visual-reviewer
                      game-accessibility-auditor + compliance-and-rating-officer
                      release-and-trailer-producer + community-pr-and-creator-manager
                      telemetry-and-postlaunch-analyst (Day-1 / Week-1 hotfix)
        ▼  [G6: Gold / Ship Gate]
```

### Module Packs & Profiles (`profiles.json` — 11 profiles)

| Profile | Included | Skills | Default engine / use case |
|---|---|---:|---|
| `indie` *(alias: `indie-godot`)* | `skills/` (47) + `engines/godot-4` | 48 | **Default Indie (`Godot 4.x`)** — 2D, 2.5D, 3D |
| `indie-core` | `skills/` (47) | 47 | Engine-agnostic core |
| `aa` | `skills/` (47) + `engines/unreal-engine-5` + `packs/aa/` (7) | 55 | **Default AA (`Unreal Engine 5.x`)** |
| `aa-multiplayer` | `aa` + `packs/multiplayer/` (4) | 59 | AA online games (`UE5`) |
| `aaa` | `aa` + `packs/multiplayer/` (4) + `packs/aaa/` (7) | 66 | **Default AAA (`Unreal Engine 5.x`)** |
| `web-rpg` | `indie-core` + `packs/web-games/` (2) | 49 | Browser / async *via WWW* RPGs (`sfgame`-like: PostgreSQL ACID, MoR vs Stripe, `paper-doll` 2D, race test) |
| `web-rpg-mobile` | `web-rpg` + `packs/mobile/` (1) | 50 | Browser RPGs with Android/iOS wrappers |
| `mobile` | `indie-core` + `packs/mobile/` (1) | 48 | Google Play (`API 36`, `12×14`) / Apple App Store / EU DMA |
| `multiplayer` | `indie-core` + `packs/multiplayer/` (4) | 51 | Engine-agnostic co-op / PvP pack |
| `indie-blood` | `indie-core` + `engines/blood-engine` | 48 | Optional experimental side-pack (`anomalyco/blood 0.0.26`) |

Extra genre packs in `packs/genres/`: `deckbuilder-roguelite`, `topdown-survival-horror` (total **73** `SKILL.md` files).

### Deterministic Helper Scripts & Evals (21 Python scripts)

- **Repo tooling (`scripts/`):** `validate_skills.py`, `run_evals.py` (13 golden cases in `evals/studio-eval-cases.json`), `sync_to_project.py` (SHA-256 drift manifest + `--profile`), `smoke_test_tools.py`.
- **Skill & pack scripts:** `scan_takeover.py` (G0 repo auditor), `test_race_condition.py` (via-WWW concurrency/dupe tester), `pixel_snap.py`, `check_palette_ramps.py`, `generate_2d_normals.py`, `sprite_tools.py`, `check_tile_seam.py`, `check_saturation_as_drawn.py`, `check_contrast.py`, `generate-ui-assets.py`, `analyze_audio.py`, `sim_balance.py`, `check_abi_sync.py`, `check_i18n.py` (`--require-en-humanized`), `audit_provenance.py`, `comfyui_batch.py`, `blockout_template.py` (Blender `bpy`).

### Repository Structure

```text
game-studio-skills/
├── ORG_CHART.md        # 47 core roles (11 depts) + 26 pack roles (Handoff IN/OUT)
├── PIPELINE.md         # Dual entry (G0 / G1) and stage gates G0–G6
├── profiles.json       # 11 named module profiles (Godot 4 Indie, UE5 AA/AAA)
├── evals/              # 13 golden contract eval cases
├── scripts/            # Validator, eval runner, SHA-256 syncer, smoke tests
├── templates/          # 7 templates: takeover-audit, game-brief, art-bible, gate, handoff, bug, provenance
├── skills/             # 47 core roles (each <= 500 lines)
├── packs/              # engines/ (godot-4, unreal-engine-5, optional blood-engine), genres/ (2), web-games/ (2), mobile/ (1), multiplayer/ (4), aa/ (7), aaa/ (7)
├── AGENTS.md · CONTRIBUTING.md · SECURITY.md · CHANGELOG.md
```

### Quick Start & Install

```sh
# Full local verification (matches GitHub Actions Node 24 CI)
python3 scripts/validate_skills.py
python3 scripts/run_evals.py
python3 -m py_compile scripts/*.py skills/*/scripts/*.py packs/*/*/scripts/*.py
python3 scripts/smoke_test_tools.py

# Dry-run syncing a profile into your game repo
python3 scripts/sync_to_project.py --target ../my-indie-game/skills --profile indie --dry-run          # Godot 4 (48)
python3 scripts/sync_to_project.py --target ../my-aa-game/skills    --profile aa --dry-run             # UE5 (55)
python3 scripts/sync_to_project.py --target ../my-aaa-game/skills   --profile aaa --dry-run            # UE5 (66)
python3 scripts/sync_to_project.py --target ../my-web-rpg/skills    --profile web-rpg-mobile --dry-run # 50
python3 scripts/sync_to_project.py --target ../my-coop-game/skills  --profile multiplayer --dry-run    # 51
```

**Claude Code plugin:**
```text
/plugin marketplace add empios/game-studio-skills
/plugin install game-studio-skills@game-studio-skills
```

**Other agents (Skills CLI / Codex / Cursor / Antigravity):** copy or sync only the skill directories you need (`skills/<slug>/` and relevant `packs/<group>/<slug>/`) with `scripts/sync_to_project.py`.

---

<a id="polski"></a>

## Polski

Modularny zestaw **73 skilli** ułożonych jak prawdziwe studio gier: **47 ról rdzenia** w 11 działach oraz **26 opcjonalnych ról pakietowych**, z dwoma głównymi silnikami:

- **Indie → `Godot 4.x`** (`packs/engines/godot-4`, MIT, linia `4.6–4.8+`: Jolt domyślnie, `TileMapLayer`, HDR/`wasm64`, `GUT`/`GdUnit4`)
- **AA i AAA → `Unreal Engine 5.x`** (`packs/engines/unreal-engine-5`, `5.8`: `Substrate`, `MegaLights`, `Lumen Lite`, `GAS`, `CommonUI`, `World Partition`, `PSO Precaching`, `RunUAT`)

Każdy skill odpowiada za jedną czynność, ma jawne wejście i wyjście (`Handoff IN / OUT`), mówi czego **nie robi** (*negative space*) i podlega **bramkom jakości `G0–G6`**. `studio-producer` ładuje tylko 1–3 role potrzebne w danym kroku, bez zapychania kontekstu.

### Dwa wejścia do studia

1. **Wejście 1 — Przejmujemy grę w trakcie tworzenia (`Takeover / Brownfield`, bramka `G0`):**
   `studio-producer` → `takeover-and-baseline-auditor` ([`templates/takeover-audit.md`](templates/takeover-audit.md) + automatyczny skaner *read-only* `scripts/scan_takeover.py`) zakłada punkt powrotu (`git tag`), robi *smoke-launch*, mapuje `G1–G6` (`PASS / PARTIAL / MISSING / WAIVED_LEGACY`), klasyfikuje moduły (`KEEP / REFACTOR / REPLACE / CUT`), oznacza nieznane assety jako `UNKNOWN_LEGACY`, kolejkuje teksty PL/EN bez `humanized: true` i wpina projekt we właściwą bramkę bez przepisywania od zera.
2. **Wejście 2 — Tworzymy grę od nowa (`Greenfield`, bramka `G1`):**
   `studio-producer` → `game-director-brief` ([`templates/game-brief.md`](templates/game-brief.md)) + `genre-mood-director` → pełny ciąg `G1 → G2 → G3 → G4 → G5 → G6`.

### Zasady studia

- **Jedna czynność = jeden pracownik:** 47 ról bazowych w 11 działach (`skills/`); silniki, rozszerzenia skali, sieci, WWW, mobile i gatunki trzymamy osobno w `packs/`.
- **Klimat przed grafiką:** `genre-mood-director`, `color-script-and-lighting-mood` i `audio-and-pacing-mood-curator` ustalają ton, paletę i profil dźwiękowy bez klisz przed makietami.
- **Makiety przed kodem (`G2`):** 1-stronicowy `game-brief.md` i symulacja balansu; greybox poziomów z testem BFS; makiety kadrów 2D, *scale lineup* i sylwetki (`mockup-2d-artist`); makiety UI (`1280×720` i `1280×800`); blockouty 3D w Blenderze (`clay`, sylwetka, `turntable` przez `bpy` w `blender-3d-mockup`) przed retopo, UV i wypalaniem map.
- **Hybrydowy pipeline artu (`G3`):** Etap 1 w subskrypcji (np. Nano Banana / Pro / 2 / 3) tworzy *moodboard*, *turnaroundy* i jedną zatwierdzoną klatkę wzorcową (*anchor frame*). Etap 2 w lokalnym ComfyUI (`workflow_api.json` z blokadą seeda) produkuje serie wariantów, *inpaint*, ControlNet/IP-Adapter, tekstury *tileable* i *upscale*.
- **Podział UI:** `anti-ai-slop-design` pilnuje warstwy *chrome* (launchery, portale, ustawienia, strony), a `game-ui-designer` diegetycznego UI gry (`Godot Control/Theme`, `UE5 CommonUI/UMG`, Canvas, 9-slice). Obie role przechodzą audyt `game-accessibility-auditor` (w tym **EAA** Dyrektywa `(UE) 2019/882` od `28.06.2025`).
- **Obowiązkowa redakcja PL i EN (`G5`, obie kopie lokalnie offline):** każdy tekst PL trafia do `polish-editor-humanizer` ([`empios/humanizer-polish`](https://github.com/empios/humanizer-polish) v1.6.0, MIT), a każdy tekst EN do `english-editor-humanizer` ([`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2, MIT, © 2025 Siqi Chen). Liczby, zmienne i mechanika pozostają nietknięte.
- **Provenance i prawo UE/PL (`12.2026`):** każdy asset trafia do `provenance-ledger.json` (blokada free-tier bez praw komercyjnych oraz pułapek `MiniMax H3` / `apple-amlr`), z kontrolą **Steamworks AI Disclosure**, **PEGI 2026**, **EU AI Act Art. 50** (od `02.08.2026`), **EU CPC ws. walut wirtualnych** (egzekwowanie od `30.09.2026`), **Polski `KSeF`** (`01.01.2027`) / **VAT OSS**, **EAA** i minimalizacji **RODO**.

### Paczki i profile (`profiles.json` — 11 profili)

| Profil | Zakres | Liczba skilli | Domyślny silnik / zastosowanie |
|---|---|---:|---|
| `indie` *(alias: `indie-godot`)* | `skills/` (47) + `engines/godot-4` | 48 | **Domyślny Indie (`Godot 4.x`)** — 2D, 2.5D, 3D |
| `indie-core` | `skills/` (47) | 47 | Czysty rdzeń bez konkretnego silnika |
| `aa` | `skills/` (47) + `engines/unreal-engine-5` + `packs/aa/` (7) | 55 | **Domyślny AA (`Unreal Engine 5.x`)** |
| `aa-multiplayer` | `aa` + `packs/multiplayer/` (4) | 59 | Gry sieciowe w skali AA (`UE5`) |
| `aaa` | `aa` + `packs/multiplayer/` (4) + `packs/aaa/` (7) | 66 | **Domyślny AAA (`Unreal Engine 5.x`)** |
| `web-rpg` | `indie-core` + `packs/web-games/` (2) | 49 | Gry *via WWW* (`sfgame`-like: schemat PostgreSQL ACID, MoR vs Stripe, `paper-doll` 2D, race test) |
| `web-rpg-mobile` | `web-rpg` + `packs/mobile/` (1) | 50 | Gry *via WWW* z wrapperami Android/iOS |
| `mobile` | `indie-core` + `packs/mobile/` (1) | 48 | Google Play (`API 36`, `12×14`) / Apple App Store / UE DMA |
| `multiplayer` | `indie-core` + `packs/multiplayer/` (4) | 51 | Co-op / PvP (niezależnie od silnika) |
| `indie-blood` | `indie-core` + `engines/blood-engine` | 48 | Opcjonalny eksperymentalny pakiet (`anomalyco/blood 0.0.26`) |

Dodatkowe pakiety gatunkowe w `packs/genres/`: `deckbuilder-roguelite`, `topdown-survival-horror` (łącznie **73** pliki `SKILL.md`).

### Szybki start i instalacja

```sh
# Pełna weryfikacja lokalna (to samo co w GitHub Actions CI na Node 24)
python3 scripts/validate_skills.py
python3 scripts/run_evals.py
python3 -m py_compile scripts/*.py skills/*/scripts/*.py packs/*/*/scripts/*.py
python3 scripts/smoke_test_tools.py

# Podgląd syndykacji wybranej paczki do repo gry
python3 scripts/sync_to_project.py --target ../my-indie-game/skills --profile indie --dry-run          # Godot 4 (48)
python3 scripts/sync_to_project.py --target ../my-aa-game/skills    --profile aa --dry-run             # UE5 (55)
python3 scripts/sync_to_project.py --target ../my-aaa-game/skills   --profile aaa --dry-run            # UE5 (66)
python3 scripts/sync_to_project.py --target ../my-sfgame/skills     --profile web-rpg-mobile --dry-run # 50
python3 scripts/sync_to_project.py --target ../my-coop-game/skills  --profile multiplayer --dry-run    # 51
```

Dokumentacja: [`ORG_CHART.md`](ORG_CHART.md) · [`PIPELINE.md`](PIPELINE.md) · [`AGENTS.md`](AGENTS.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`SECURITY.md`](SECURITY.md) · [`CHANGELOG.md`](CHANGELOG.md).

**Claude Code (plugin):**
```text
/plugin marketplace add empios/game-studio-skills
/plugin install game-studio-skills@game-studio-skills
```

**Pozostałe agenty (Skills CLI / Codex / Cursor / Antigravity):** kopiuj lub synchronizuj wyłącznie potrzebne katalogi (`skills/<slug>/` i wybrane `packs/<grupa>/<slug>/`) przez `scripts/sync_to_project.py`.

---

## License / Licencja

[MIT](LICENSE) © 2026 Paweł Włodarczyk (`empios`).
Vendored upstream copies:
- `skills/polish-editor-humanizer/references/`: [`empios/humanizer-polish`](https://github.com/empios/humanizer-polish) v1.6.0 (MIT, © 2025 Siqi Chen, © 2026 `empios`).
- `skills/english-editor-humanizer/references/`: [`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2 (MIT, © 2025 Siqi Chen).
