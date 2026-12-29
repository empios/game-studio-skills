# Changelog

Wszystkie istotne zmiany w repozytorium `game-studio-skills`.

## [2.2.0] - 2026-12-29 *(Frozen Baseline)*

### Dopracowane i domknięte
- **Offline `empios/humanizer-polish` v1.6.0 (MIT, SHA `b42d464eef9c081fac179427412fcbab200667b0`):** lokalna kopia `references/humanizer-polish-SKILL.md` (379 linii) + `references/humanizer-polish-LICENSE` w `skills/polish-editor-humanizer/` (oba humanizery — PL i EN — działają w 100% offline!).
- **Czystka pozostałości `blood-engine`:** podmiana keywordów w `.claude-plugin/plugin.json` (`godot`, `unreal-engine`, `web-rpg`) oraz uogólnienie `build_crest_blood()` → `build_crest_emblem()` (`ui_crest_emblem.webp` / `crestEmblem`) w `skills/game-ui-designer/scripts/generate-ui-assets.py`.
- **Startery `references/` dla głównych silników i *via WWW*:**
  - `packs/engines/godot-4/references/ci-and-gitignore.md` (`.gitignore` + `.github/workflows/godot-export.yml` + notatka `COOP/COEP`),
  - `packs/engines/unreal-engine-5/references/gitattributes-and-runuat.md` (Git LFS `lockable` dla `.uasset`/`.umap` + `.gitignore` + `RunUAT BuildCookRun`),
  - `packs/web-games/via-www-game-architect/references/auth-mail-and-e2e.md` (`Argon2id`, `SPF/DKIM/DMARC`, `Playwright` `390×844` + `1280×720`, `k6`).
- Zaktualizowany eval `pl-humanizer-protects-numbers` (`13` przypadków w `evals/studio-eval-cases.json`) oraz `README.md`.

## [2.1.0] - 2026-12-29

### Zmienione (główne silniki: `Godot 4.x` dla Indie · `Unreal Engine 5.x` dla AA/AAA)
- **Nowy domyślny pakiet silnika Indie — `packs/engines/godot-4/`:** linia `4.6–4.8+` (MIT, **Jolt Physics** od `4.6`, HDR/`wasm64` od `4.7`), kompozycja `Node`/`Resource`, typowany GDScript, `TileMapLayer`, `Forward+`/`Mobile`/`Compatibility`, `Control`/`Theme`/`NinePatchRect`, `GUT`/`GdUnit4`, CI `--headless --export-release`.
- **Nowy domyślny pakiet silnika AA/AAA — `packs/engines/unreal-engine-5/`:** linia `5.8` (`06.2026`: `Mesh Terrain`, produkcyjne `MegaLights`, `Lumen Lite`, `Substrate`, `Dataflow`, `Chaos Cloth/Destruction`), podział C++/`GAS` vs Blueprinty, `Enhanced Input` + `CommonUI`, `World Partition`/`OFPA`/`HLOD`, `PSO Precaching`, `Unreal Insights`, lockowanie binarnych `.uasset` (Perforce/LFS) i `RunUAT BuildCookRun`.
- **Przesunięcie domyślnych profili (`profiles.json`):** `indie` (alias `indie-godot`) → `47 + godot-4 = 48`; `aa` → `47 + UE5 + 7 AA = 55`; `aa-multiplayer` → `59`; `aaa` → `47 + UE5 + 7 AA + 4 MP + 7 AAA = 66`; `indie-core` → `47` (bez silnika).
- **Odsunięcie `blood-engine` do roli opcjonalnego pakietu (`--profile indie-blood`):** uogólniono `game-ui-designer`, `anti-ai-slop-design`, `qa-formal-and-soak-tester`, `systems-designer`, `engine-architect`, `PIPELINE.md`, `ORG_CHART.md`, `routing-table.md`, `templates/game-brief.md`, `templates/takeover-audit.md` i dwujęzyczne `README.md`. Dodano eval `engine-defaults-godot-indie-ue5-aa-aaa` (`13` przypadków w `evals/studio-eval-cases.json`).

## [2.0.0] - 2026-12-29

### Dodane (Fala 3 — testy kontraktowe `evals/`, skaner `G0`, szablony i higiena repo)
- **`evals/studio-eval-cases.json` + `scripts/run_evals.py` (podpięte do CI!):** `12` złotych przypadków weryfikujących niezmienniki routingu (`G0` vs `G1`), blokady (`MiniMax H3`, `apple-amlr`, `Suno/AIVA` free tier), prawo UE/PL (`30.09.2026`, `02.08.2026`, `01.01.2027`, `EAA`), lokalnego `blader/humanizer` v5.0.2, `packs/web-games`, `packs/mobile` oraz spójność wszystkich `10` profili w `profiles.json`.
- **`skills/takeover-and-baseline-auditor/scripts/scan_takeover.py`:** deterministyczny skaner *read-only* dla bramki **`G0`** (wykrywa stack, brakujące artefakty `G1–G6`, `UNKNOWN_LEGACY`, brak `humanized: true`, ryzyka `Date.now()`/`localStorage` i rekomenduje profil + bramkę wejścia; test `#18` w `smoke_test_tools.py`).
- **Gotowe szablony i rozszerzenia (`references/`):**
  - `skills/build-and-devops-engineer/references/ci-and-deploy-templates.md` (`butler`, SteamPipe `.vdf`, `build-manifest.json`),
  - `skills/telemetry-and-postlaunch-analyst/references/event-schema.example.json` (`9` zdarzeń bez PII z `decisionQuestion`),
  - `skills/community-pr-and-creator-manager/references/creator-outreach-kit.md` (`creator-list.csv` + *press pitch* EN `< 120` słów),
  - pogłębienie obu pakietów gatunkowych (`packs/genres/deckbuilder-roguelite`, `packs/genres/topdown-survival-horror`).
- **Higiena publicznego repo:** `CONTRIBUTING.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/skill-proposal.yml`.
- Zaktualizowane dwujęzyczne `README.md` (`71` skilli, `21` skryptów Python, `10` profili, `evals/`).

## [1.11.0] - 2026-12-29

### Dodane (Fala 2 — szablony i testy pod gry *via WWW* + `packs/mobile/`)
- **`packs/web-games/via-www-game-architect/`:**
  - `references/postgres-acid-schema.sql`: startowy schemat PostgreSQL (`worlds`/`world_id` pod *sharding/merge*, `accounts`, `characters`, `items`, `quests`, `battles`/`BattleLog`, `guilds`, *append-only* `economy_ledger`, `idempotency_keys`, `payment_events`).
  - `references/mor-vs-stripe-eu-2026.md`: porównanie `MoR` vs `Stripe + VAT OSS` + `KSeF` (`01.01.2027`) + EU CPC (`30.09.2026`).
  - `scripts/test_race_condition.py`: wielowątkowy tester współbieżności/duplikacji z wbudowanym `--selftest` (test `#17` w `smoke_test_tools.py`).
- **`packs/web-games/async-rpg-loop-and-guilds-designer/references/paper-doll-2d-spec.md`:** specyfikacja modularnych warstw postaci 2D (`Z-index`, kotwice, maski włosów, *tint masks* pod rzadkość).
- **`packs/mobile/mobile-store-publishing/`:** nowy pakiet dystrybucji mobilnej (`Google Play API 36`, bramka `12×14`, usuwanie konta in-app + URL, `Apple $99/rok`, *Sign in with Apple*, `ATT`, UE `DMA`, `Capacitor/TWA`).
- Nowe profile w `profiles.json`: **`mobile`** (`48`) i **`web-rpg-mobile`** (`50`); CI kompiluje teraz również `packs/*/*/scripts/*.py`.

## [1.10.0] - 2026-12-29

### Dodane i zaktualizowane (Fala 1 — prawo UE/PL 2025–2027 + CI Node 24)
- **`compliance-and-rating-officer` (`SKILL.md` + `references/pegi-2026-and-steam-ai.md`):**
  - **EU CPC — waluty wirtualne (`21.03.2025` → działania od `30.09.2026`):** jawne ceny w PLN/EUR, brak presji czasowej, pułapka 14-dniowego odstąpienia przy zakupie waluty wirtualnej oraz status projektu DFA.
  - **EU AI Act Art. 50 (od `02.08.2026`):** znakowanie maszynowe dostawców, ujawnianie *deepfake*, łagodniejsza forma dla fikcji (Art. 50(4), nie zwolnienie) i progi kar Art. 99.
  - **Polska: `KSeF` (`01.01.2027`) + `VAT OSS`:** koniec zwolnień przejściowych (`<= 10 000 PLN`/mies. i faktur z kas) `31.12.2026` + sprzedaż B2C *via WWW* (`VAT OSS` vs *Merchant of Record*).
- **`game-accessibility-auditor`:** dodano regułę **EAA (Dyrektywa `(UE) 2019/882`, od `28.06.2025`)** dla sklepów, logowania, checkoutu, aplikacji mobilnych i nowych usług online w UE.
- **CI (`.github/workflows/validate-skills.yml`):** podbicie `actions/checkout@v4` → **`@v6`** i `actions/setup-python@v5` → **`@v6`** (Node 24 — usunięcie ostrzeżeń deprecacji Node 20).

## [1.9.0] - 2026-12-29

### Dodane (pakiet gier *via WWW* w stylu `sfgame` — `packs/web-games/`)
- **`packs/web-games/via-www-game-architect/`:** architektura *server-authoritative* HTTP/REST + `PostgreSQL` ACID, leniwe timery UTC (`ends_at`), transakcje `SELECT ... FOR UPDATE` + `Idempotency-Key` (test `10` równoległych żądań przeciw *dupe*), serwerowy *battle replay* (`BattleLog` + `Skip`), bezpieczeństwo web (`HttpOnly`, `CSRF`, `CSP`, `IDOR`, *append-only ledger*, *rate limit*, usuwanie konta RODO), responsywne PWA (`390×844` + `1280×720`) i `visibilitychange`.
- **`packs/web-games/async-rpg-loop-and-guilds-designer/`:** pętla sesji `2–5 min`, `FTUE < 120 s`, misje (`złoto vs XP vs czas/item`), warta, arena/Elo, lochy, krzywa `D1/D7/D30/D90` (`F2P` vs `paying`), asynchroniczne gildie/wojny, eventy weekendowe bez *dark patterns* i przegląd **PEGI 2026**.
- Nowy profil **`web-rpg`** w `profiles.json` (`indie 47 + 2 = 49` skilli), aktualizacja `ORG_CHART.md`, `README.md`, `PIPELINE.md`, `routing-table.md`, `plugin.json`, `marketplace.json` i `smoke_test_tools.py`.

## [1.8.0] - 2026-12-29

### Dodane (dwa wejścia do studia: przejęcie gry `G0` vs nowa gra `G1`)
- **`#47` `skills/takeover-and-baseline-auditor/`** (Dział 0 — Kierownictwo i Produkcja) + szablon **`templates/takeover-audit.md`**:
  - **Wejście 1 (`Takeover / Brownfield`, bramka `G0`):** przejęcie gry w trakcie tworzenia bez ślepego przepisywania od zera — punkt powrotu (`git tag`/backup), *smoke-launch* + zrzuty *baseline*, *reverse brief* As-Is, macierz bramek `G1–G6` (`PASS / PARTIAL / MISSING / WAIVED_LEGACY`), klasyfikacja `KEEP / REFACTOR / REPLACE / CUT`, audyt `UNKNOWN_LEGACY` assetów oraz nieprzeredagowanych tekstów PL/EN, dobór profilu z `profiles.json` i plan 1. sprintu wyłącznie stabilizacyjnego.
- **Zaktualizowany `studio-producer` (`SKILL.md` + `routing-table.md`) i `PIPELINE.md`:** jawna klasyfikacja wejścia (`G0` Takeover vs `G1` Greenfield), pętla redakcji PL i EN (lokalny `blader/humanizer` v5.0.2) oraz aktualizacja `ORG_CHART.md`, `README.md`, `profiles.json` (`47/48/51/54/58/65`), `plugin.json`, `marketplace.json` i `smoke_test_tools.py`.

## [1.7.0] - 2026-12-29

### Dodane i rozdzielone (3 moduły: Indie · AA · AAA + Multiplayer + offline `blader/humanizer`)
- **Moduł 1 — Indie (`skills/`, 46 ról w 11 działach):**
  - `#46` **`skills/narrative-writer-en/`** (Dział 9): dedykowany angielski pisarz/copywriter (*native EN*, `en-US`/`en-GB`, bez kalek z PL), z obowiązkowym handoffem do `english-editor-humanizer`.
  - **Lokalny vendor offline [`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2 (MIT, SHA `897c4c2d4ba6af94e842382c0a1df9fea419e121`):** pełny `references/blader-humanizer-SKILL.md` (408 linii) + `references/blader-humanizer-LICENSE` w `skills/english-editor-humanizer/`.
- **Moduł 2 — AA (`packs/aa/`, 7 osobnych pracowników zamiast jednego pliku `packs/scopes/aa-production`):**
  - `technical-artist-tools`, `graphics-and-lighting-engineer`, `environment-3d-biome-artist`, `quest-and-dialogue-designer`, `combat-and-encounter-designer`, `camera-and-cinematics-director`, `games-ux-researcher`.
- **Moduł 3 — AAA (`packs/aaa/`, 7 osobnych pracowników zamiast `packs/scopes/aaa-global-and-bizdev`):**
  - `console-porting-and-cert-qa`, `lqa-and-culturalization-lead`, `voice-director-and-vo-pipeline`, `liveops-and-monetization-designer`, `trust-safety-and-player-support`, `bizdev-publishing-and-ip-manager`, `physics-mocap-and-facial-artist`.
- **Dodatek sieciowy (`packs/multiplayer/`, 4 osobnych pracowników zamiast `packs/scopes/multiplayer-games`):**
  - `multiplayer-games` (Lead Netcode), `backend-matchmaking-and-servers`, `anti-cheat-and-net-security`, `network-qa-and-soak-tester`.
- **Profile w `profiles.json`:** `indie` (alias `indie-core`, 46), `indie-blood` (47), `multiplayer` (50), `aa` (53), `aa-multiplayer` (57), `aaa` (64).
- Usunięto przestarzały katalog zbiorczy `packs/scopes/`; zaktualizowano `ORG_CHART.md`, `PIPELINE.md`, `routing-table.md`, `README.md`, `plugin.json`, `marketplace.json` i `smoke_test_tools.py`.

## [1.6.0] - 2026-12-29

### Dodane (zamknięcie modułu `indie-core` — 45 ról + pakiety `scopes/`)
- **5 nowych pracowników P0 zamykających rdzeń `indie-core` (45 skilli w 11 działach):**
  - `#41` **`skills/build-and-devops-engineer/`** (Dział 7): CI/CD samej gry, SteamPipe/`butler`, kanał `beta`/rollback, minimalny *crash reporting* zgodny z RODO.
  - `#42` **`skills/music-composer-and-middleware/`** (Dział 8): adaptacyjna muzyka (*stems*, RTPC, `Wwise`/`FMOD`/lokalne `ACE-Step` Apache/MIT), bezwzględny zakaz darmowych planów Suno/AIVA.
  - `#43` **`skills/marketing-and-capsule-artist/`** (Dział 5): kapsuły Steam, okładka `itch.io` (`630×500`), wektorowe logo na osobnej warstwie i *Shelf Test* obok `3` *comps*.
  - `#44` **`skills/community-pr-and-creator-manager/`** (Dział 10): Discord, devlogi, lista `200–400` twórców, *press pitch* `< 120` słów (redakcja PL/EN przez humanizery) i pętla bugów z recenzji.
  - `#45` **`skills/telemetry-and-postlaunch-analyst/`** (Dział 10): minimalna telemetria RODO (`<= 20` zdarzeń, brak PII), lejek FTUE i runbook hotfixu *Day-1/Week-1*.
- **3 nowe opcjonalne pakiety modułowe w `packs/scopes/` (łącznie `6` pakietów):**
  - **`packs/scopes/multiplayer-games/`**: specjalista od gier sieciowych / co-op / PvP (`P2P+Relay` vs `Authoritative` vs `Rollback` vs `Lockstep`, prediction/reconciliation/lag comp, `ReplayTape` hash-check *desyncu*, testy straty pakietów/reconnect, Docker, anti-cheat, moderacja i `PEGI 18+` dla otwartego czatu).
  - **`packs/scopes/aa-production/`**: Tech Art/Tools (`ArtOps`), Graphics/Lighting, 3D Environment/Biome/Hero Prop, Quest/Dialogue Branching, Combat/Encounter, Camera/Cinematics, UXR.
  - **`packs/scopes/aaa-global-and-bizdev/`**: Console Cert (`TRC`/`TCR`/`Lotcheck`, *interruption/compatibility QA*), LQA (`CJK`/`RTL`), VO/dubbing + zgody na głos, LiveOps bez *dark patterns*, Trust & Safety, BizDev/IP/umowy wydawnicze, fizyka/mocap/*facial rigging*.
- **Profile modułów (`profiles.json`) + flaga `--profile` w `scripts/sync_to_project.py`:** `indie-core`, `indie-blood`, `multiplayer`, `aa`, `aaa` oraz testy dry-run profili w `scripts/smoke_test_tools.py`.
- Aktualizacja `ORG_CHART.md`, `PIPELINE.md`, `skills/studio-producer/references/routing-table.md`, `README.md`, `plugin.json` i `marketplace.json`.

## [1.5.1] - 2026-12-29

### Ulepszone
- **`skills/english-editor-humanizer/`** podpięty bezpośrednio pod **[`blader/humanizer`](https://github.com/blader/humanizer) v5.0.2 (MIT, © 2025 Siqi Chen)**: lokalna integracja w workflow, skrót `references/blader-humanizer-26-patterns.md` (sekcje A–F, reguły *weak alone*, ochrona przed *prompt injection* w szkicach), aktualizacja `ORG_CHART.md` i `plugin.json`.

## [1.5.0] - 2026-12-29

### Dodane
- **Nowy pracownik #39 — `skills/sprite-25d-and-hd2d-artist/` (Dział 3 — Dział 2D i 2.5D):** pre-render 3D→2D (`5` kątów + mirror = `8` kierunków, kąty `26,57° / 35,26° / 53,13°`), 5 pułapek HD-2D billboardów (alpha-scissor, shaderowe skalowanie pod cienie, `depth / focus_distance`, wiatr w całych pikselach sztuki), *Y-sorting* / *Z-fighting* i *sprite stacking*.
- **Nowy pracownik #40 — `skills/english-editor-humanizer/` (Dział 9 — Narracja, Lokalizacja i Redakcja PL/EN):** obowiązkowa bramka redakcyjna angielskiego copy (Steam, karty, dialogi, tutorial, patch notes) usuwająca wzorce AI-slopu EN przy `100%` ochronie liczb, placeholderów i glosariusza.
- **`skills/sprite-and-atlas-engineer/scripts/generate_2d_normals.py`:** deterministyczny generator tangent-space normal map 2D działający **per komórka** (2-przebiegowy *Chamfer distance dome* + relief Sobela luminancji, `opengl` `+Y` / `directx` `-Y`, zero przeciekania między klatkami).
- Flaga opt-in `--require-en-humanized` w `skills/localization-manager/scripts/check_i18n.py` oraz testy `#14` i EN-gate w `scripts/smoke_test_tools.py`.

### Ulepszone
- **`character-and-animation-2d-artist`:** *keyframes first*, hybryda *skeletal/cutout* vs *frame-by-frame* (ostrzeżenie dla pixel artu), budżety `idle 4–6` / `walk 6–8` / `attack 4–8` + przytrzymane *anticipation*, *smear frames* i *overlapping action*.
- **`genre-mood-director` & `art-director`:** twórcze ograniczenia medium, test **2–3 *style lanes* na tych samych 2 obiektach** + test miniatury `0,3 s` bez loga + pomiar czasu produkcji 1 propa + zwięzły przewodnik `10–15` stron.
- **`narrative-writer`, `localization-manager`, `release-and-trailer-producer`, `ORG_CHART.md` (40 ról w 11 działach), `PIPELINE.md`, `routing-table.md`, `README.md`, `plugin.json`, `marketplace.json`.**

## [1.4.0] - 2026-12-29

### Dodane
- **Nowy pracownik #38 — `skills/animation-and-rigging-artist/` (Dział 4 — Dział 3D i Animacja):** rigging 3D (`>= 3` pętle krawędzi na stawach, rozdział `RIG_DEF` vs `RIG_CTRL`), *weight painting*, retargeting, IK/foot-lock (`foot slide < 3 mm`), wykresy prędkości / łuki, grafy przejść (`anim-state-machine.json`), `anim-events.json` (`footstep`/`impact`/`cancel`) i koordynacja mikro-ruchów UI/menu.
- **`skills/playtest-visual-reviewer/references/blind-playtest-protocol.md`:** protokół ślepego playtestu z ludźmi (*„zamknij się i patrz”*, macierz `Częstotliwość × Wpływ`, podział QA vs playtest vs oficjalne demo).

### Poprawione (klasyczny i współczesny game dev poza AI)
- **`release-and-trailer-producer/references/store-specs-2026.md`:** korekta `Coming Soon` z `T-12 tyg.` na **`6–12 mies.`** przed premierą; progi wishlist `06.2026` (`5k/8k/50k/90k`), mediana konwersji GameDiscoverCo **`10,5%`** (`0,5×/1×/2×`), Next Fest `02.2026` (mediana **`806`**), krótsze demo targowe vs domowe.
- **`game-director-brief` & `templates/game-brief.md`:** zdanie pozycjonujące (*„jak X, ale lepsze dla Y, bo Z”*), `3` wydane *comps*, *„dla kogo NIE jest”*, *runway* i osoba z prawem weta.
- **`scope-and-change-controller`:** *Vertical Slice* jako kontrakt zakresu, *„iteracja zastępuje, creep dokłada”*, lista cięć „6 mies. wcześniej” i odświeżanie konkurencji gatunku na bramkach.
- **`level-designer`:** FTUE / *kishōtenketsu* (4 kroki bez ścian tekstu, bezpieczna prezentacja zagrożeń / na NPC).
- **`art-director`:** gradient jasności Valve Dota 2 (ciemniej u stóp → jaśniej na głowie/torsie), *areas of rest vs detail* i *hue shifting* w rampach.
- **`game-feel-and-juice`:** *hit-stop* `40–160 ms`, mechaniki *forgiveness* (*coyote time* `80–150 ms`, *input buffer* `100–120 ms`, *early fall*, *anti-gravity apex*, *corner clip*), zasada izolacji efektów (*wyłącz wszystkie i dodawaj po jednym*).
- **`ui-wireframe-mockup`, `game-ui-designer`, `game-accessibility-auditor`:** animowane menu główne + widoczne logo, dynamiczne ikony klawiatura↔pad, niepokazywanie waluty meta na menu od 1. sekundy, wskaźnik częstości daltonizmu (`~1/12` mężczyzn, `~1/200` kobiet).
- Aktualizacja `ORG_CHART.md` (38 ról w 11 działach), `PIPELINE.md` (G3–G5), `routing-table.md`, `README.md`, `plugin.json`, `marketplace.json`.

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
