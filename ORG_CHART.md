# Schemat organizacyjny studia (`ORG_CHART.md`)

**47 ról (skilli)** w **11 działach** (rdzeń `indie-core`) + **26 skilli pakietowych** (`engines`: domyślnie `godot-4` dla Indie i `unreal-engine-5` dla AA/AAA, plus `packs/aa`, `packs/aaa`, `packs/multiplayer`, `packs/web-games`, `packs/mobile`, `genres`).

## Dział 0 — Kierownictwo i Produkcja (3)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `studio-producer` | Producent / Router | Prośba użytkownika (Wejście 1 lub 2!), `studio/board.md` | Wybór wejścia (`G0` vs `G1`), plan sprintu, 1–3 skille, status bramek G0–G6 | Nie pisze kodu, nie rysuje, nie projektuje mechanik |
| `takeover-and-baseline-auditor` | Audytor Przejęcia i *Baseline* (**G0**) | Istniejące repo / prototyp / build | `studio/takeover-audit.md`, *reverse brief*, `KEEP/REFACTOR/REPLACE/CUT`, bramka wejścia `G1–G6`, profil | Nie przepisuje gry od zera, nie dodaje funkcji przed `G0` |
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

## Dział 5 — Kierownictwo Artystyczne, Key Art i Hybrydowy Pipeline Graficzny (5)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `art-director` | Art Director | `game-brief.md`, `mood-dossier.md`, `color-script.md` | `art/art-bible.md` + werdykt odbioru makiet 2D/3D i *anchor frame* | Nie uruchamia ComfyUI ani nie tnie sprite'ów |
| `concept-gen-subscription` | Concept Artist (Etap 1: Nano Banana) | `art/art-bible.md`, `mood-dossier.md`, brief assetu | Moodboard, turnaroundy, zatwierdzony *anchor frame* + metadane promptu | Nie robi batchowej produkcji wariantów (to ComfyUI) |
| `comfyui-local-pipeline` | ComfyUI Production Artist (Etap 2: lokalnie) | *Anchor frame* z Nano Banana (G3) | `workflow_api.json`, batchowe serie wariacji/inpaint/upscale/tekstur + seedy | Nie wymyśla kierunku stylu od zera |
| `asset-provenance-archivist` | Archiwista Licencji i Provenance AI | Każdy nowy asset (obraz/font/3D/audio) | Zweryfikowany `assets/provenance-ledger.json` (0 anonimowych plików) | Nie udziela porady prawnej (`compliance-and-rating-officer`) |
| `marketing-and-capsule-artist` | Marketing & Steam Capsule Artist | `art-bible.md`, `3` *comps*, `art/anchors/` | Kapsuły Steam, okładka `itch.io` (`630×500`), warianty `A/B`, raport *Shelf Test* | Nie generuje *anchor frames* do gry (`concept-gen-subscription`) ani nie pisze copy (`narrative-writer`) |

## Dział 6 — UI, UX i Dostępność (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `ui-wireframe-mockup` | UX / Wireframe Designer | `game-brief.md`, `gdd-systems.md` | Makiety ekranów (`1280×720` / `1280×800`), przepływy, limity tekstu +35% PL | Nie pisze produkcyjnego CSS ani tekstur 9-slice |
| `game-ui-designer` | Diegetic Game UI Designer | Zatwierdzone makiety UI + `art-bible.md` | Diegetyczne HUD, karty/dossier, 9-slice WebP, motywy, `ui-kit.html` | Nie projektuje portali/stron marketingowych |
| `anti-ai-slop-design` | UI Craft & Chrome Auditor | Makieta / kod portalu, launchera, menu, strony | Dopracowany *chrome* + wynik bramki 7 osi (`>= 4/5`) | Nie usuwa świadomej diegetyki wewnątrz HUD-u gry |
| `game-accessibility-auditor` | Accessibility Specialist (XAG/GAG) | Makiety lub działający build UI | Raport kontrastu (`check_contrast.py`), nawigacji, błysków, Steam Deck | Nie przeprojektowuje całej estetyki gry |

## Dział 7 — Inżynieria Gry (5)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `engine-architect` | Architekt Silnika i ABI | `gdd-systems.md`, wymagania platform | ADR, granica `caps: []` / headless, kontrakt ABI + `check_abi_sync.py` | Nie implementuje dekoracji UI ani narracji |
| `gameplay-engineer` | Programista Gameplayu | Zatwierdzone specy i makiety z G2 | Czysty kod logiki gry z zachowaniem niezmienników i obsługą błędów | Nie zmienia balansu ani mechanik „po drodze” |
| `game-ai-engineer` | AI & Encounter Programmer | `gdd-systems.md`, blueprint poziomu | FSM/BT/Utility AI, pathfinding, *telegraphing*, separacja roju | Nie generuje grafik/modeli wrogów |
| `save-input-and-perf-engineer` | Save / Input / Perf Engineer | Kontrakt stanu, budżety FPS/bundla | Format zapisu z checksumem + migracje, `ReplayTape`, `InputMap`, raport budżetów | Nie zmienia zasad rozgrywki |
| `build-and-devops-engineer` | Build, DevOps & Release Engineer | Działający build + platformy docelowe | CI/CD gry (`build-game.yml`), skrypty SteamPipe/`butler`, *crash reporter* RODO, kanał `beta`/rollback | Nie zmienia zasad gry (`gameplay-engineer`) ani nie klika „Publish” bez zgody człowieka |

## Dział 8 — Audio, VFX, Muzyka i Game Feel (4)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `game-feel-and-juice` | Game Feel & Juice Specialist | Działający Vertical Slice | Raport *scan* + wdrożony *apply*: hit-stop, trauma shake, squash/stretch | Nie rusza hitboxów ani balansu liczbowego |
| `procedural-audio-and-sfx` | Sound Designer (Procedural / Foley) | `audio/sound-direction.md`, lista `AudioEvent` | Kod syntezy Web Audio/PCM lub WAV, panorama 2D, raport `analyze_audio.py` | Nie pisze dialogów ani muzyki z płatnych API |
| `music-composer-and-middleware` | Composer & Adaptive Audio Specialist | `audio/sound-direction.md`, fazy z `gdd-systems.md` | `audio/music-map.md`, *stems* / RTPC (`Wwise`/`FMOD`/lokalne `ACE-Step`), licencje | Nie tworzy foley/UI SFX (`procedural-audio-and-sfx`), **zakaz Suno/AIVA free tier** |
| `vfx-and-shader-artist` | Technical VFX & Shader Artist | `art-bible.md`, `color-script.md`, limity FPS | Cząsteczki, raycast cienie, mgła, shadery (`<= 3 Hz` fotosensytywność) | Nie generuje ilustracji tła |

## Dział 9 — Narracja, Lokalizacja i Obowiązkowa Redakcja PL/EN (5)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `narrative-writer` | Narrative Designer & Copywriter (PL) | `game-brief.md`, `mood-dossier.md`, `gdd-systems.md` | `lore-bible.md`, dialogi, teksty kart, opisy sklepowe PL (szkic) | **Nie zamyka PL bez `polish-editor-humanizer`**, nie pisze natywnych kampanii EN (`narrative-writer-en`) |
| `narrative-writer-en` | English Narrative Writer (native EN) | `game-brief.md`, `lore-bible.md`, `maxLen` | Natywne szkice EN: dialogi, *barks*, karty, Steam/itch, *pitch*, *patch notes* | **Nie zamyka EN bez `english-editor-humanizer`**, nie pisze PL (`narrative-writer`) |
| `localization-manager` | Localization Lead (PL/EN/i18n) | Szkice tekstów i stringi z kodu | Klucze JSON/CSV, glosariusz, liczebniki PL, raport `check_i18n.py` | Nie zatwierdza stylu PL/EN bez redaktorów humanizer |
| `polish-editor-humanizer` | Redaktor Języka Polskiego | Każdy tekst PL kierowany do gracza | Tekst zredagowany wg `empios/humanizer-polish` (0 zmienionych liczb!) | Nie zmienia mechaniki, efektów ani tekstu EN |
| `english-editor-humanizer` | Redaktor Języka Angielskiego | Każdy tekst EN kierowany do gracza | Tekst EN zredagowany wg **lokalnego `blader/humanizer` v5.0.2 (MIT)** (`humanized: true`) | Nie zmienia mechaniki, kluczy JSON ani tekstu PL |

## Dział 10 — QA, Weryfikacja, Wydanie, Społeczność i Compliance (6)

| Pracownik (slug) | Rola | Wejście (IN) | Wyjście (OUT) | Deleguje (nie robi) |
|---|---|---|---|---|
| `qa-formal-and-soak-tester` | QA Formal & Soak Engineer | Build + kod reguł + `ReplayTape` | Testy unit/property/model check/soak + raporty bugów z seedem | Nie naprawia kodu produktu bez zgłoszenia |
| `playtest-visual-reviewer` | Playtester & Visual QA | Działający build (`1280×720` / `800`) | Zrzuty klatek kluczowych, 0 błędów konsoli, raport dowodowy UI/UX | Nie podmienia ręcznie assetów |
| `release-and-trailer-producer` | Release, Marketing & Trailer | Zatwierdzony build z G5 + teksty PL/EN po redakcji | Checklist Steam/itch, tagi, GIF `< 10 MB`, trailer `1080p` | Nie publikuje na żywo bez decyzji człowieka |
| `community-pr-and-creator-manager` | Community, PR & Creator Manager | `3` *comps*, Coming Soon, press-kit, demo | `creator-list.csv` (`200–400`), *press pitch* `< 120` słów (PL/EN po humanizerze), Discord, pętla bugów | Nie montuje trailera, nie rysuje kapsuł, **zero wysyłki bez zgody człowieka** |
| `telemetry-and-postlaunch-analyst` | Telemetry & Post-Launch Analyst | `gdd-systems.md`, cele FTUE, wymogi RODO | `analytics/event-schema.json` (`<= 20` zdarzeń, brak PII), lejek FTUE, runbook *Day-1/Week-1* | Nie buduje F2P *LiveOps* ani nie zastępuje oceny prawnej |
| `compliance-and-rating-officer` | Compliance & Rating Officer | `provenance-ledger.json`, GDD, telemetria | Szkic Steam AI Disclosure, self-check PEGI 2026, RODO, audyt licencji OSS | Nie zastępuje licencjonowanego radcy prawnego |

## Pakiety modułowe (`packs/` — 26 skilli ładowanych per skala/projekt)

### Silniki (3) i gatunki (2)
- `packs/engines/godot-4` — **domyślny silnik Indie** (`Godot 4.x`, `4.6–4.8+`, MIT, Jolt, `TileMapLayer`, HDR/`wasm64`, `Control`/`Theme`, `GUT`/`GdUnit4`).
- `packs/engines/unreal-engine-5` — **domyślny silnik AA/AAA** (`UE 5.x`, linia `5.8`: `Substrate`, `MegaLights`, `Lumen Lite`, `GAS`, `CommonUI`, `World Partition`, `PSO Precaching`, `Unreal Insights`, `RunUAT`).
- `packs/engines/blood-engine` — opcjonalny pakiet eksperymentalny (`anomalyco/blood 0.0.26`).
- `packs/genres/deckbuilder-roguelite` — niezmienniki talii, ekonomia usuwania kart, pacing bossów.
- `packs/genres/topdown-survival-horror` — napięcie, zasoby światła/amunicji, pętle korytarzy.

### Gry *via WWW* (`sfgame`-like): `packs/web-games/` (2 role)
- `via-www-game-architect` (backend *server-authoritative* REST + `PostgreSQL` ACID, `references/postgres-acid-schema.sql`, `references/mor-vs-stripe-eu-2026.md`, `scripts/test_race_condition.py`, bezpieczeństwo web `HttpOnly/CSRF/CSP/IDOR`, PWA `390×844` + `1280×720`).
- `async-rpg-loop-and-guilds-designer` (pętla sesji `2–5 min`, `FTUE < 120 s`, karczma/misje `złoto vs XP vs czas`, warta, lochy, arena/Elo, gildie asynchroniczne, `references/paper-doll-2d-spec.md`, PEGI 2026).

### Mobile (`Google Play` / `App Store` / *Web→Mobile*): `packs/mobile/` (1 rola)
- `mobile-store-publishing` (`API 36`, bramka `12×14`, usuwanie konta in-app + URL, Apple `$99/rok`, *Sign in with Apple*, `ATT`, UE `DMA`, `Capacitor/TWA`).

### Dodatek sieciowy: `packs/multiplayer/` (4 role)
- `multiplayer-games` — Lead Netcode (`P2P+Relay` vs `Authoritative` vs `Rollback` vs `Lockstep`, prediction/lag comp, *desync hash*).
- `backend-matchmaking-and-servers` — *stateless lobby*, kontenery `Docker`, *reconnect*, migracja hosta, brak wycieku IP.
- `anti-cheat-and-net-security` — *zero-trust* wobec klienta, *rate limits*, `report/block/mute`, PEGI `18+` dla czatu/UGC.
- `network-qa-and-soak-tester` — symulacja `150–250 ms` lagu, `5–10%` straty pakietów, *reconnect* na zmianie fazy, *soak test*.

### Moduł 2: AA — `packs/aa/` (7 ról)
- `technical-artist-tools` (`ArtOps`: batch importery, walidatory budżetów/*texel density*, LOD, *shader presets*).
- `graphics-and-lighting-engineer` (`Forward`/`Deferred`, HDR, GI/*lightmaps*, *wet surfaces*, profile `Low/Med/High`).
- `environment-3d-biome-artist` (modułowe kity, *trim sheets*, *foliage*, *decals*, *hero props*, *environmental storytelling*).
- `quest-and-dialogue-designer` (grafy zadań, flagi stanu, *fail-safes* przeciw *soft-lockom*, `Ink`/`Yarn`/JSON).
- `combat-and-encounter-designer` (budżety `DPS/TTK`, fazy bossów, `startup/active/recovery/i-frames`, *encounter points*).
- `camera-and-cinematics-director` (kamera *damping/look-ahead/occlusion*, *motion sickness*, *storyboard*, *Skip!*).
- `games-ux-researcher` (`UXR`: badania bez podpowiedzi, mapy cieplne zgonów/wahania, macierz `Częstotliwość × Wpływ`).

### Moduł 3: AAA — `packs/aaa/` (7 ról)
- `console-porting-and-cert-qa` (`TRC`/`TCR`/`Lotcheck`, *interruption QA*, *compatibility QA*, *min-spec*).
- `lqa-and-culturalization-lead` (test `> 2` języków w żywym buildzie, `CJK`, `RTL`, ucięcia, kulturalizacja).
- `voice-director-and-vo-pipeline` (casting, pisemne zgody głosowe / zakaz nieautoryzowanego AI, `CHAR_SCENE_LINE_TAKE`, *lip-sync*).
- `liveops-and-monetization-designer` (*feature flags / remote config*, sezony/eventy, zero *dark patterns* UE/DSA, PEGI 2026).
- `trust-safety-and-player-support` (kolejka zgłoszeń, *Code of Conduct*, odwołania, ochrona nieletnich, *SLA* supportu).
- `bizdev-publishing-and-ip-manager` (*pitch deck*, `P&L`, ryzyka umów wydawniczych / *recoupment* / **IP**, *outsourcing*).
- `physics-mocap-and-facial-artist` (fizyka/ragdoll/destrukcja, budżet CPU, *mocap cleanup*, fotogrametria, *facial blendshapes*).

## Profile modułów (`profiles.json` — 11 profili)

Wybieraj jednym parametrem w `scripts/sync_to_project.py --profile <nazwa>`:
- `indie` (alias: `indie-godot`) — **Moduł 1: Indie z `Godot 4.x`** (**48**).
- `indie-core` — czysty rdzeń Indie bez silnika (**47**).
- `aa` — **Moduł 2: AA z `Unreal Engine 5.x`** (**55**).
- `aa-multiplayer` — `aa` (`UE5`) + `packs/multiplayer/*` (**59**).
- `aaa` — **Moduł 3: AAA z `Unreal Engine 5.x`** (**66**).
- `web-rpg` — gry *via WWW* (`sfgame`-like): `indie-core` + `packs/web-games/*` (**49**).
- `web-rpg-mobile` — `web-rpg` + `packs/mobile/*` (**50**).
- `mobile` — `indie-core` + `packs/mobile/*` (**48**).
- `multiplayer` — `indie-core` + `packs/multiplayer/*` (**51**).
- `indie-blood` — opcjonalny pakiet eksperymentalny `engines/blood-engine` (**48**).
