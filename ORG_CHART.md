# Schemat organizacyjny studia (`ORG_CHART.md`)

**40 ról (skilli)** w **11 działach** — każdy pracownik ma jedno zadanie, jawne wejście (*Handoff IN*), jawne wyjście (*Handoff OUT*) i wyraźny *Negative Space* (komu deleguje resztę).

## Dział 0 — Kierownictwo i Produkcja (2)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `studio-producer` | Producent / Router | Prośba użytkownika, `studio/board.md` | Plan sprintu, wybrane 1–3 skille, status bramek G1–G6 | Nie pisze kodu, nie rysuje, nie projektuje mechanik |
| `scope-and-change-controller` | Kontroler Zakresu i Zmian | Nowy pomysł, wniosek o zmianę, `game-brief.md` | Decyzja keep/cut (`/cut`), mapa propagacji zmian w GDD/UI/testach/L10n | Nie decyduje o stylu artu ani implementacji |

## Dział 1 — Game Design i Balans (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `game-director-brief` | Creative Director | Pomysł / wywiad z użytkownikiem | `design/game-brief.md` (1 strona + *non-goals*) | Nie pisze kodu ani szczegółowych tabel liczb |
| `systems-designer` | Systems Designer | Zatwierdzony `game-brief.md` | `design/gdd-systems.md` (maszyny faz, niezmienniki, przypadki brzegowe) | Nie robi makiet UI, nie balansuje Monte Carlo |
| `economy-balancer` | Economy & Balance Designer | `design/gdd-systems.md` | Tabele kosztów/obrażeń + raport symulatora `sim_balance.py` | Nie pisze fabuły ani kodu silnika |
| `level-designer` | Level & Procgen Designer | `game-brief.md`, metryki postaci | Greybox 2D / spec `procgen` + test łączności BFS i pacingu | Nie robi 3D (Blender) ani artu kafelków (`environment-and-tilemap-2d-artist`) |

## Dział 2 — Klimat i Tożsamość Gatunkowa (3)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `genre-mood-director` | Dyrektor Klimatu i Gatunku | `design/game-brief.md` | `design/mood-dossier.md` (referencje poza kliszami, filary emocji, zakazane tropy) | Nie ustala hexów (`color-script-and-lighting-mood`) ani nie pisze kodu audio |
| `color-script-and-lighting-mood` | Color Script & Lighting Mood Artist | `design/mood-dossier.md` | `art/color-script.md` (oś barw i jasności, temperatura światła, `70/20/10`) | Nie generuje obrazków ani nie pisze shaderów/CSS |
| `audio-and-pacing-mood-curator` | Kurator Klimatu Audio i Tempa | `design/mood-dossier.md` | `audio/sound-direction.md` (paleta brzmień, rola ciszy, krzywa napięcia) | Nie programuje Web Audio ani nie bada clippingu WAV (`procedural-audio-and-sfx`) |

## Dział 3 — Dział 2D i 2.5D: Makiety, Środowiska, Animacja, HD-2D (5)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `mockup-2d-artist` | 2D Mockup / Composition Artist | `mood-dossier.md`, `color-script.md`, greybox | Makiety `1280×720` (`BG/MG/ACTORS/FG/UI`), *scale lineup*, czarne sylwetki (G2!) | Nie tnie atlasów ani nie robi blokoutów 3D |
| `environment-and-tilemap-2d-artist` | 2D Environment & Tilemap Artist | Makiety 2D (G2), *anchor frame* (G3), ComfyUI | Tileset (16/47 bitmask), *decals*, *parallax*, raport `check_tile_seam.py` | Nie projektuje kolizji/BFS (`level-designer`) ani postaci |
| `character-and-animation-2d-artist` | 2D Character & Animation Artist | *Scale lineup* (G2), *anchor frame* (G3) | *Keyframes first*, paski klatek / *skeletal* + *smear* + `timing-sheet.json` | Nie pakuje atlasu (`sprite-and-atlas-engineer`) ani nie koduje AI |
| `sprite-and-atlas-engineer` | 2D Sprite & Atlas Tech Artist | Surowe paski/arkusze 2D | Wycięte klatki, `pixel_snap.py`, `check_palette_ramps.py`, `generate_2d_normals.py`, atlas WebP+JSON | Nie projektuje ramek 9-slice UI (`game-ui-designer`) |
| `sprite-25d-and-hd2d-artist` | 2.5D / HD-2D Technical Artist | Makiety 2D (G2), model/rig 3D lub `1×4` orto (G3) | Pre-render `5`/`8` kier. (`26,57°/35,26°/53,13°`), `camera-25d.json`, billboardy HD-2D, *sprite stack*, normal mapy | Nie tnie zwykłych atlasów (`sprite-and-atlas-engineer`) ani nie robi retopo 3D |

## Dział 4 — Dział 3D i Animacja: Makiety, Produkcja, Rigging (3)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `blender-3d-mockup` | Blender Blockout / Greybox Artist | Brief wymiarowy, referencje 2D / Nano Banana | `*.blend` + skrypty `bpy`, rendery *clay*, sylwetka, *turntable* (bramka G2!) | Nie robi retopo, UV ani eksportu końcowego GLB |
| `blender-3d-production` | 3D Production Artist | Zaakceptowany blockout z G2 | Retopo, UV, bake map, LOD0–2, `*.glb` + test *round-trip* i manifest | Nie zmienia proporcji bez zgody `art-director` / G2 |
| `animation-and-rigging-artist` | Technical Animator & Rigger | Model `LOW` (`>= 3` pętle na stawach), referencje `0°/90°` | Rig (`RIG_DEF`/`RIG_CTRL`), klipy `*.glb`/`.fbx`, `anim-state-machine.json`, `anim-events.json`, mikro-ruch UI | Nie rysuje sprite-sheetów 2D (`character-and-animation-2d-artist`) ani nie robi *hit-stop* (`game-feel-and-juice`) |

## Dział 5 — Kierownictwo Artystyczne i Hybrydowy Pipeline Graficzny (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `art-director` | Art Director | `game-brief.md`, `mood-dossier.md`, `color-script.md` | `art/art-bible.md` + werdykt odbioru makiet 2D/3D i *anchor frame* | Nie uruchamia ComfyUI ani nie tnie sprite'ów |
| `concept-gen-subscription` | Concept Artist (Etap 1: Nano Banana) | `art/art-bible.md`, `mood-dossier.md`, brief assetu | Moodboard, turnaroundy, zatwierdzony *anchor frame* + metadane promptu | Nie robi batchowej produkcji wariantów (to ComfyUI) |
| `comfyui-local-pipeline` | ComfyUI Production Artist (Etap 2: lokalnie) | *Anchor frame* z Nano Banana (G3) | `workflow_api.json`, batchowe serie wariacji/inpaint/upscale/tekstur + seedy | Nie wymyśla kierunku stylu od zera |
| `asset-provenance-archivist` | Archiwista Licencji i Provenance AI | Każdy nowy asset (obraz/font/3D/audio) | Zweryfikowany `assets/provenance-ledger.json` (0 anonimowych plików) | Nie udziela porady prawnej (`compliance-and-rating-officer`) |

## Dział 6 — UI, UX i Dostępność (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `ui-wireframe-mockup` | UX / Wireframe Designer | `game-brief.md`, `gdd-systems.md` | Makiety ekranów (`1280×720` / `1280×800`), przepływy, limity tekstu +35% PL | Nie pisze produkcyjnego CSS ani tekstur 9-slice |
| `game-ui-designer` | Diegetic Game UI Designer | Zatwierdzone makiety UI + `art-bible.md` | Diegetyczne HUD, karty/dossier, 9-slice WebP, motywy, `ui-kit.html` | Nie projektuje portali/stron marketingowych |
| `anti-ai-slop-design` | UI Craft & Chrome Auditor | Makieta / kod portalu, launchera, menu, strony | Dopracowany *chrome* + wynik bramki 7 osi (`>= 4/5`) | Nie usuwa świadomej diegetyki wewnątrz HUD-u gry |
| `game-accessibility-auditor` | Accessibility Specialist (XAG/GAG) | Makiety lub działający build UI | Raport kontrastu (`check_contrast.py`), nawigacji, błysków, Steam Deck | Nie przeprojektowuje całej estetyki gry |

## Dział 7 — Inżynieria Gry (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `engine-architect` | Architekt Silnika i ABI | `gdd-systems.md`, wymagania platform | ADR, granica `caps: []` / headless, kontrakt ABI + `check_abi_sync.py` | Nie implementuje dekoracji UI ani narracji |
| `gameplay-engineer` | Programista Gameplayu | Zatwierdzone specy i makiety z G2 | Czysty kod logiki gry z zachowaniem niezmienników i obsługą błędów | Nie zmienia balansu ani mechanik „po drodze” |
| `game-ai-engineer` | AI & Encounter Programmer | `gdd-systems.md`, blueprint poziomu | FSM/BT/Utility AI, pathfinding, *telegraphing*, separacja roju | Nie generuje grafik/modeli wrogów |
| `save-input-and-perf-engineer` | Save / Input / Perf Engineer | Kontrakt stanu, budżety FPS/bundla | Format zapisu z checksumem + migracje, `ReplayTape`, `InputMap`, raport budżetów | Nie zmienia zasad rozgrywki |

## Dział 8 — Audio, VFX i Game Feel (3)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `game-feel-and-juice` | Game Feel & Juice Specialist | Działający Vertical Slice | Raport *scan* + wdrożony *apply*: hit-stop, trauma shake, squash/stretch | Nie rusza hitboxów ani balansu liczbowego |
| `procedural-audio-and-sfx` | Sound Designer (Procedural / Foley) | `audio/sound-direction.md`, lista `AudioEvent` | Kod syntezy Web Audio/PCM lub WAV, panorama 2D, raport `analyze_audio.py` | Nie pisze dialogów ani muzyki z płatnych API |
| `vfx-and-shader-artist` | Technical VFX & Shader Artist | `art-bible.md`, `color-script.md`, limity FPS | Cząsteczki, raycast cienie, mgła, shadery (`<= 3 Hz` fotosensytywność) | Nie generuje ilustracji tła |

## Dział 9 — Narracja, Lokalizacja i Obowiązkowa Redakcja PL/EN (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `narrative-writer` | Narrative Designer & Copywriter | `game-brief.md`, `mood-dossier.md`, `gdd-systems.md` | `lore-bible.md`, dialogi, teksty kart, opisy sklepowe (szkic) | **Nie zamyka tekstu PL bez `polish-editor-humanizer` ani EN bez `english-editor-humanizer`!** |
| `localization-manager` | Localization Lead (PL/EN/i18n) | Szkice tekstów i stringi z kodu | Klucze JSON/CSV, glosariusz, liczebniki PL, raport `check_i18n.py` | Nie zatwierdza stylu PL/EN bez redaktorów humanizer |
| `polish-editor-humanizer` | Redaktor Języka Polskiego | Każdy tekst PL kierowany do gracza | Tekst zredagowany wg `empios/humanizer-polish` (0 zmienionych liczb!) | Nie zmienia mechaniki, efektów ani tekstu EN |
| `english-editor-humanizer` | Redaktor Języka Angielskiego | Każdy tekst EN kierowany do gracza | Tekst EN zredagowany wg `blader/humanizer` v5.0.2 (`0` zmienionych liczb/placeholderów, `humanized: true`) | Nie zmienia mechaniki, kluczy JSON ani tekstu PL |

## Dział 10 — QA, Weryfikacja, Wydanie i Compliance (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `qa-formal-and-soak-tester` | QA Formal & Soak Engineer | Build + kod reguł + `ReplayTape` | Testy unit/property/model check/soak + raporty bugów z seedem | Nie naprawia kodu produktu bez zgłoszenia |
| `playtest-visual-reviewer` | Playtester & Visual QA | Działający build (`1280×720` / `800`) | Zrzuty klatek kluczowych, 0 błędów konsoli, raport dowodowy UI/UX | Nie podmienia ręcznie assetów |
| `release-and-trailer-producer` | Release, Marketing & Trailer | Zatwierdzony build z G5 + teksty PL po redakcji | Checklist Steam/itch, tagi, kapsuły, GIF `< 10 MB`, trailer `1080p` | Nie publikuje na żywo bez decyzji człowieka |
| `compliance-and-rating-officer` | Compliance & Rating Officer | `provenance-ledger.json`, GDD, telemetria | Szkic Steam AI Disclosure, self-check PEGI 2026, RODO, audyt licencji OSS | Nie zastępuje licencjonowanego radcy prawnego |

## Pakiety kontekstowe (`packs/` — ładowane tylko per projekt)

- `packs/engines/blood-engine` — `anomalyco/blood 0.0.26` (`caps: []`, `std.SoA`, `std.hot`, ABI WASM↔JS).
- `packs/genres/deckbuilder-roguelite` — niezmienniki talii, ekonomia usuwania kart, pacing bossów.
- `packs/genres/topdown-survival-horror` — napięcie, zasoby światła/amunicji, pętle korytarzy.
