# Takeover & Baseline Audit — `<NAZWA GRY>` (`G0`)

- **Data:** `YYYY-MM-DD` · **Repo / Branch / SHA:** `<repo>@<branch> (<sha>)`
- **Punkt powrotu (tag/backup):** `baseline-takeover-YYYY-MM-DD`
- **Rekomendowany profil (`profiles.json`):** `indie (Godot 4) | indie-core | web-rpg | web-rpg-mobile | mobile | multiplayer | aa (UE5) | aa-multiplayer | aaa (UE5) | indie-blood`
- **Werdykt G0:** `PASS | PASS WITH WAIVERS | BLOCKED`

## 1. Co działa dzisiaj (*As-Is Snapshot*)
- **Silnik / stack / zależności:**
- **Smoke-launch (1 komenda?):** `TAK / NIE` — wynik / błędy konsoli:
- **Testy / CI:** `PASS / FAIL / BRAK`
- **Zrzuty baseline (`1280×720` / `1280×800`):** ścieżka lub `BRAK`
- **Reverse brief (1 zdanie — czym gra jest dzisiaj):**

## 2. Macierz bramek wejściowych (`G1–G6`)
| Bramka | Stan | Co już jest | Czego brakuje / dług | Decyzja |
|---|---|---|---|---|
| **G1: Concept & Mood** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |
| **G2: Mockup / Blockout** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |
| **G3: Anchor Art** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |
| **G4: Vertical Slice** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |
| **G5: Content & PL/EN Lock** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |
| **G6: Gold / Ship** | `PASS / PARTIAL / MISSING / WAIVED_LEGACY` | | | |

> **Wpinamy projekt do pipeline’u w bramce:** `G<N>` *(nowe funkcje i nowe assety nadal przechodzą G2/G3/G5!)*

## 3. Decyzja per obszar (`KEEP / REFACTOR / REPLACE / CUT`)
| Obszar | Decyzja | Powód / ryzyko | Właściciel (skill) |
|---|---|---|---|
| Silnik / kod / ABI | `KEEP / REFACTOR / REPLACE / CUT` | | `engine-architect` |
| Gameplay / balans | `KEEP / REFACTOR / REPLACE / CUT` | | `systems-designer` |
| Grafika 2D / 3D / styl | `KEEP / REFACTOR / REPLACE / CUT` | | `art-director` |
| UI / HUD / dostępność | `KEEP / REFACTOR / REPLACE / CUT` | | `game-ui-designer` / `anti-ai-slop-design` |
| Audio / muzyka | `KEEP / REFACTOR / REPLACE / CUT` | | `procedural-audio-and-sfx` / `music-composer-and-middleware` |
| Teksty PL / EN | `KEEP / REFACTOR / REPLACE / CUT` | brak `humanized: true`? | `polish-editor-humanizer` / `english-editor-humanizer` |
| Licencje / AI provenance | `KEEP / REFACTOR / REPLACE / CUT` | liczba `UNKNOWN_LEGACY`: | `asset-provenance-archivist` |
| Build / CI / zapis | `KEEP / REFACTOR / REPLACE / CUT` | | `build-and-devops-engineer` |

## 4. Blokery `P0` / Dług `P1` (1. sprint = tylko stabilizacja!)
- **`P0` (blokuje prace):**
  1.
- **`P1` (do spłaty przed G6):**
  1.

## 5. Plan 1. sprintu stabilizacyjnego (max 1–3 skille na krok)
1. Krok 1: `<skill>` → oczekiwany artefakt:
2. Krok 2: `<skill>` → oczekiwany artefakt:
3. Decyzja użytkownika / wyjątki (`WAIVED_LEGACY`):
