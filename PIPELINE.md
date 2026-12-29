# Pipeline Produkcyjny i Bramki Jakości (`PIPELINE.md`)

Studio obsługuje **dwa jawne wejścia** przed przejściem przez **bramki jakości (*Stage Gates*)**. Żaden pracownik nie przechodzi do produkcji docelowej, dopóki odpowiednia bramka nie ma statusu `PASS` (lub `WAIVED_LEGACY` z **G0**) w `studio/gates/gate-GN.md` (szablon: [`templates/gate-review.md`](templates/gate-review.md)).

## Dwa wejścia do studia (`Takeover` vs `Greenfield`)

```text
Wejście 1 — Przejęcie gry w trakcie (Takeover / Brownfield)
  istniejące repo / prototyp / build
    -> studio-producer -> takeover-and-baseline-auditor [G0: Takeover & Baseline Audit]
    -> punkt powrotu (git tag) + studio/takeover-audit.md (KEEP / REFACTOR / REPLACE / CUT)
    -> wybór profilu (indie / aa / aaa / multiplayer)
    -> DOSKOK do właściwej bramki (G1, G2, G3, G4, G5 lub G6) — bez przepisywania od zera!

Wejście 2 — Tworzenie gry od nowa (Greenfield)
  pomysł / brief
    -> studio-producer -> game-director-brief + genre-mood-director [G1]
    -> G2 (makiety 2D/3D/UI) -> G3 (Nano Banana -> ComfyUI) -> G4 -> G5 -> G6
```

## Tabela bramek międzyfazowych

| Bramka | Moment przejścia | Wymagane dowody (Go / No-Go) | Odpowiedzialni |
|---|---|---|---|
| **G0: Takeover & Baseline Audit** *(tylko Wejście 1!)* | Przejęcie istniejącej gry → doskok do `G1–G6` | Punkt powrotu (`git tag`/backup), wynik *smoke-launch* + zrzuty *baseline*, wypełniony `studio/takeover-audit.md` (`KEEP / REFACTOR / REPLACE / CUT`), lista `UNKNOWN_LEGACY` assetów i nieprzeredagowanych tekstów PL/EN, wybrany profil `profiles.json`, plan 1. sprintu **tylko stabilizacyjnego** (bez nowych funkcji!). | `takeover-and-baseline-auditor`, `studio-producer`, `scope-and-change-controller` |
| **G1: Concept & Mood Gate** | Faza 0 → 1 | 1-stronicowy `design/game-brief.md` + `design/mood-dossier.md` (`genre-mood-director`, `color-script-and-lighting-mood`, `audio-and-pacing-mood-curator`): *core loop*, czasowniki gracza, **dobrany klimat bez klisz**, platformy, lista `non-goals`, ryzyka + plan *Coming Soon* (`6–12 mies.`). | `game-director-brief`, `genre-mood-director`, `scope-and-change-controller`, `studio-producer` |
| **G2: Mockup / Blockout Gate** | Faza 1 → 2/3 | **Zero kodu produkcyjnego bez makiet!** (1) `gdd-systems.md` + symulacja `sim_balance.py`; (2) greybox poziomu 2D z testem łączności BFS; (3) makieta UI (`1280×720` i `1280×800`); (4) **dla gier 2D — makieta kadru `1280×720`, *scale lineup* i czarne sylwetki** (`mockup-2d-artist`); (5) **dla elementów 3D — rendery *clay*, sylwetka i *turntable* z Blendera** (`blender-3d-mockup`). | `systems-designer`, `economy-balancer`, `level-designer`, `ui-wireframe-mockup`, `mockup-2d-artist`, `blender-3d-mockup`, `art-director` |
| **G3: Anchor Art Gate** | Etap 1 art → Etap 2 art | `art/art-bible.md` + zatwierdzony *anchor frame* z subskrypcji (**Nano Banana**), zapisany prompt i metadane w `provenance-ledger.json`. Po G3 wolno odpalić batche w **lokalnym ComfyUI**, `environment-and-tilemap-2d-artist`, `character-and-animation-2d-artist`, `sprite-25d-and-hd2d-artist`, `blender-3d-production`, `animation-and-rigging-artist` oraz kapsuły *Coming Soon* (`marketing-and-capsule-artist` + start społeczności `community-pr-and-creator-manager`). | `art-director`, `concept-gen-subscription`, `marketing-and-capsule-artist`, `asset-provenance-archivist` |
| **G4: Vertical Slice Gate** | Faza 3 → 4 | Jedna pełna, grywalna pętla w docelowej jakości: czysta symulacja + ABI sprawdzone `check_abi_sync.py`, zintegrowane UI (`game-ui-designer` + `anti-ai-slop-design` `>= 4/5`), assety z `comfyui-local-pipeline` / Działu 2D i 2.5D (`check_tile_seam.py`, `sprite_tools.py`, `pixel_snap.py`, `generate_2d_normals.py`) / `blender-3d-production` / `animation-and-rigging-artist` (`foot slide < 3 mm`), CI/CD gry (`build-and-devops-engineer`), schemat minimalnej telemetrii RODO (`telemetry-and-postlaunch-analyst`), pierwszy przejazd `playtest-visual-reviewer` (`check_saturation_as_drawn.py`). | `engine-architect`, `gameplay-engineer`, `build-and-devops-engineer`, `telemetry-and-postlaunch-analyst`, `sprite-25d-and-hd2d-artist`, `animation-and-rigging-artist`, `game-ui-designer`, `anti-ai-slop-design`, `playtest-visual-reviewer` |
| **G5: Content & PL/EN-Edit Lock** | Faza 4 → 5 | Freeze mechanik i treści. Wdrożony `game-feel-and-juice`, `procedural-audio-and-sfx` (`analyze_audio.py` 0 clipów), `music-composer-and-middleware` (adaptacyjne *stems* + `100%` praw komercyjnych, zero Suno/AIVA free tier), `vfx-and-shader-artist` (`<= 3 Hz`), domknięte przejścia i mikro-ruchy menu (`animation-and-rigging-artist`). **100% tekstów PL i EN** ma `humanized: true` po `polish-editor-humanizer` i `english-editor-humanizer` (`blader/humanizer` v5.0.2 offline, `check_i18n.py --require-en-humanized` PASS). | `game-feel-and-juice`, `animation-and-rigging-artist`, `procedural-audio-and-sfx`, `music-composer-and-middleware`, `narrative-writer`, `narrative-writer-en`, `localization-manager`, `polish-editor-humanizer`, `english-editor-humanizer` |
| **G6: Gold / Ship Gate** | Faza 5 → Launch | Testy `qa-formal-and-soak-tester` (unit + property >= 24 seedy + formal model + soak), `playtest-visual-reviewer` (`0` błędów konsoli, zrzuty zweryfikowane), `game-accessibility-auditor` (`>= 4.5:1`), `save-input-and-perf-engineer` (budżety PASS), `build-and-devops-engineer` (zielony deploy na `beta`/rollback), `telemetry-and-postlaunch-analyst` (runbook *Day-1/Week-1*), `compliance-and-rating-officer` (PEGI 2026 + Steam AI Disclosure + RODO + `audit_provenance.py` 0 nieznanych plików), pakiet `release-and-trailer-producer`, `marketing-and-capsule-artist` i `community-pr-and-creator-manager`. *(Dla AA / AAA / multiplayer / gier via WWW dodatkowo role z `packs/aa/*`, `packs/aaa/*`, `packs/multiplayer/*`, `packs/web-games/*`!)* | `studio-producer` + Dział 7 (`build-and-devops-engineer`) + cały Dział 10 |

## Obowiązkowe pętle rewizji (nie pomijać!)

### A. Hybrydowy przepływ graficzny (2-etapowy)
1. `art-director` definiuje `art/art-bible.md` i budżet techniczny (wymiary, paleta, styl, zakazy).
2. `concept-gen-subscription` (np. **Nano Banana / Pro / 2 / 3**) generuje 3–5 propozycji kierunku → wybór 1 **klatki wzorcowej (*anchor frame*)** → bramka **G3**.
3. `comfyui-local-pipeline` bierze *anchor frame* i przez lokalny `workflow_api.json` produkuje warianty, spójne pozy, tła, tekstury *tileable* i *upscale* (z blokadą seeda i cache'em).
4. `sprite-and-atlas-engineer` lub `blender-3d-production` przygotowuje wersję silnikową (WebP / atlas JSON / GLB).
5. `asset-provenance-archivist` dopisuje pełny wpis do `assets/provenance-ledger.json`.

### B. Pętla redakcji PL i EN (zero AI-slopu tekstowego)
1. `narrative-writer` (PL), `narrative-writer-en` (EN) lub `localization-manager` tworzy szkic (z zachowaniem limitu znaków slotu UI i jasnej mechaniki przed klimatem).
2. **Obowiązkowe przekazanie do redakcji:** PL → **`polish-editor-humanizer`** (`empios/humanizer-polish`), EN → **`english-editor-humanizer`** (lokalny `blader/humanizer` v5.0.2 MIT).
3. Weryfikacja `check_i18n.py --require-en-humanized`: identyczne liczby/zmienne `{hp}`, `{dmg}`, formy liczebników PL i `humanized: true`.
4. Dopiero potem tekst trafia do gry, strony Steam/itch, trailera lub patch notes.

### C. Propagacja zmian designu (Zero cichych rozjazdów)
Każda zmiana po G2 (np. zmiana kosztu karty, kształtu poziomu, nazwy zasobu) przechodzi przez `scope-and-change-controller`, który aktualizuje listę dotkniętych plików: GDD → balans (`sim_balance.py`) → kod/ABI → testy (`ReplayTape`!) → UI → teksty PL (`polish-editor-humanizer`) → store page.

### D. Kontrakt arbitrażowy UI (`anti-ai-slop-design` vs `game-ui-designer`)
- **`anti-ai-slop-design`** rządzi warstwą **chrome** (launchery, portale typu `hub.html`, strony gier, press-kit, panele dev, ustawienia systemowe).
- **`game-ui-designer`** rządzi **diegetyczną warstwą w grze** (HUD, karty/dossier, minimapy, `Godot Control/Theme`, `UE5 CommonUI/UMG`, Canvas, ramki 9-slice) — przy zachowaniu kontrastu `>= 4.5:1`, hierarchii 1-do-3 i umiaru ozdobników.
