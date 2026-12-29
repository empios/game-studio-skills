# Tabela Routingu Studia (`studio-producer`)

| Typ zadania / sygnał w prośbie | Wywołaj skill (max 1–3 naraz) |
|---|---|
| **Wejście 1: Przejęcie gry w trakcie**, audyt istniejącego repo/buildu, *rescue* | `studio-producer` → `takeover-and-baseline-auditor` *(bramka **G0**!)* |
| **Wejście 2: Nowa gra od zera**, pomysł, pitch, zakres pierwszej wersji | `studio-producer` → `game-director-brief` → `scope-and-change-controller` *(bramka **G1**)* |
| **Dobór klimatu do gatunku**, ton, referencje, anty-klisze | `genre-mood-director` |
| **Paleta nastroju, *color script*, światło, kontrast wartości** | `color-script-and-lighting-mood` |
| **Kierunek dźwiękowy, cisza, krzywa napięcia audio** | `audio-and-pacing-mood-curator` |
| Zmiana kosztu/zasady po G2, cięcie zakresu | `scope-and-change-controller` |
| Mechaniki, maszyna faz, przypadki brzegowe | `systems-designer` |
| Balans kart, HP, obrażeń, ekonomii, drop rate | `economy-balancer` |
| Układ mapy, pokoje, pacing, `procgen`, BFS | `level-designer` |
| **Makieta 2D**, kompozycja `1280×720`, *scale lineup*, sylwetki | `mockup-2d-artist` |
| **Tileset 2D**, autotiling 16/47, *parallax*, szwy kafelków | `environment-and-tilemap-2d-artist` |
| **Animacja postaci 2D**, klatki kluczowe, *cutout*, `timing-sheet` | `character-and-animation-2d-artist` |
| Cięcie sprite-sheetów, chroma-key, `pixel_snap`, normal mapy 2D, atlas WebP | `sprite-and-atlas-engineer` |
| **Sprite’y 2.5D, HD-2D billboardy, pre-render 3D→2D, *sprite stacking*** | `sprite-25d-and-hd2d-artist` *(po G2/G3!)* |
| **Makieta 3D**, greybox 3D, proporcje, kamera | `blender-3d-mockup` |
| Finalny model 3D, retopo, UV, bake, LOD, GLB | `blender-3d-production` *(po G2!)* |
| **Rigging 3D, animacja, retargeting, IK/foot-lock, state machine, mikro-ruch UI** | `animation-and-rigging-artist` *(po G2/G3!)* |
| Spójność stylu, *art bible*, odbiór makiet i kotwicy | `art-director` |
| Koncept, *moodboard*, *anchor frame* (subskrypcja) | `concept-gen-subscription` *(np. Nano Banana)* |
| Batch wariantów, inpaint, upscale, tekstury lokalnie | `comfyui-local-pipeline` *(po G3!)* |
| Rejestr AI / licencji fontów / obrazów / audio | `asset-provenance-archivist` |
| **Kapsuły Steam, okładka `itch.io` (`630×500`), *Shelf Test*, miniatura A/B** | `marketing-and-capsule-artist` *(po G3!)* |
| Szkic/wireframe ekranu, układ HUD przed kodem | `ui-wireframe-mockup` |
| Diegetyczne HUD, karty, 9-slice, motywy w grze | `game-ui-designer` *(po G2!)* |
| Portal, launcher (`hub.html`), strona gry, panel dev | `anti-ai-slop-design` |
| Kontrast, daltonizm, klawiatura/pad, Steam Deck | `game-accessibility-auditor` |
| Architektura czystego rdzenia, ABI / snapshoty | `engine-architect` |
| Kodowanie zatwierdzonych mechanik i reguł | `gameplay-engineer` *(po G2!)* |
| Zachowanie wrogów, FSM/BT, pathfinding, *telegraphing* | `game-ai-engineer` |
| Save/load, migracje, `ReplayTape`, `InputMap`, FPS/WASM | `save-input-and-perf-engineer` |
| **CI/CD gry, SteamPipe/`butler`, crash reporting, kanał `beta`/rollback** | `build-and-devops-engineer` *(G4/G6)* |
| Hit-stop, screen shake, squash & stretch, odczucie gry | `game-feel-and-juice` |
| Web Audio synteza, SFX, ambient loop, głośność | `procedural-audio-and-sfx` |
| **Muzyka adaptacyjna, warstwy (*stems*), RTPC, `Wwise`/`FMOD`/`ACE-Step`** | `music-composer-and-middleware` *(po G1, przed G5)* |
| Cząsteczki, światła, cienie, shadery, mgła | `vfx-and-shader-artist` |
| Lore, dialogi, opisy kart, tekst sklepu PL | `narrative-writer` → `polish-editor-humanizer` |
| **Natywne copy EN (karty, dialogi, Steam, pitch, patch notes)** | `narrative-writer-en` → `english-editor-humanizer` |
| Klucze JSON/CSV, PL/EN, liczebniki, glosariusz | `localization-manager` → `polish-editor-humanizer` / `english-editor-humanizer` |
| Dowolna redakcja polskiego tekstu bez zmiany sensu | `polish-editor-humanizer` |
| Dowolna redakcja angielskiego tekstu bez zmiany sensu | `english-editor-humanizer` *(lokalny `blader/humanizer` v5.0.2)* |
| Testy unit (`GUT`/`GdUnit4`, `Unreal Automation`), property-based, soak, bugi | `qa-formal-and-soak-tester` |
| **Silnik Indie (domyślny): Godot 4.x (`TileMapLayer`, `Jolt`, `Control`, CI)** | `packs/engines/godot-4` *(`--profile indie`)* |
| **Silnik AA/AAA (domyślny): Unreal Engine 5.x (`GAS`, `CommonUI`, `PSO`, `RunUAT`)** | `packs/engines/unreal-engine-5` *(`--profile aa` / `aaa`)* |
| Przejazd w przeglądarce, zrzuty ekranu, błędy konsoli | `playtest-visual-reviewer` |
| Steam/itch checklist, tagi, GIF, trailer | `release-and-trailer-producer` |
| **Discord, devlogi, lista `200–400` twórców, press pitch, recenzje** | `community-pr-and-creator-manager` *(PL/EN humanizer!)* |
| **Telemetria RODO (`<= 20` zdarzeń), lejek FTUE, hotfix *Day-1/Week-1*** | `telemetry-and-postlaunch-analyst` *(G4–postlaunch)* |
| PEGI 2026, Steam AI Disclosure, RODO, licencje OSS | `compliance-and-rating-officer` |
| **Multiplayer: netcode, rollback, lockstep, desync hash** | `packs/multiplayer/multiplayer-games` *(`--profile multiplayer`)* |
| **Multiplayer: lobby, matchmaking, Docker server, reconnect** | `packs/multiplayer/backend-matchmaking-and-servers` |
| **Multiplayer: anti-cheat, zero-trust, rate limit, czat PEGI 18+** | `packs/multiplayer/anti-cheat-and-net-security` |
| **Multiplayer: testy lag/packet loss/chaos/soak sieciowy** | `packs/multiplayer/network-qa-and-soak-tester` |
| **AA: ArtOps, batch importery, walidatory budżetów, shader presets** | `packs/aa/technical-artist-tools` *(`--profile aa`)* |
| **AA: Forward/Deferred, HDR, GI/lightmaps, profile Low/Med/High** | `packs/aa/graphics-and-lighting-engineer` |
| **AA: modułowe kity 3D, trim sheets, foliage, hero props** | `packs/aa/environment-3d-biome-artist` |
| **AA: grafy zadań, fail-safes soft-lock, Ink/Yarn dialogi** | `packs/aa/quest-and-dialogue-designer` |
| **AA: budżety DPS/TTK, fazy bossów, parry/i-frames, fale** | `packs/aa/combat-and-encounter-designer` |
| **AA: kamera damping/occlusion, storyboard, cutscenki + Skip** | `packs/aa/camera-and-cinematics-director` |
| **AA: badania użyteczności, mapy cieplne, niezależny raport UXR** | `packs/aa/games-ux-researcher` |
| **AAA: TRC/TCR/Lotcheck, interruption/compatibility QA** | `packs/aaa/console-porting-and-cert-qa` *(`--profile aaa`)* |
| **AAA: LQA w żywym buildzie (`>2` jęz., CJK, RTL, kulturalizacja)** | `packs/aaa/lqa-and-culturalization-lead` |
| **AAA: VO casting, zgody głosowe/AI, `CHAR_SCENE_LINE_TAKE`, lip-sync** | `packs/aaa/voice-director-and-vo-pipeline` |
| **AAA: LiveOps, remote config, monetyzacja bez dark patterns** | `packs/aaa/liveops-and-monetization-designer` |
| **AAA: Trust & Safety, moderacja, odwołania, SLA supportu** | `packs/aaa/trust-safety-and-player-support` |
| **AAA: pitch deck, P&L, umowy wydawnicze, IP/sequel, outsourcing** | `packs/aaa/bizdev-publishing-and-ip-manager` |
| **AAA: fizyka/ragdoll/destrukcja, mocap cleanup, facial blendshapes** | `packs/aaa/physics-mocap-and-facial-artist` |
| **Gry via WWW (`sfgame`-like): backend ACID, `ends_at` UTC, `Idempotency`, CSRF/IDOR, PWA** | `packs/web-games/via-www-game-architect` *(`--profile web-rpg`)* |
| **Gry via WWW (`sfgame`-like): pętla `2–5 min`, karczma, lochy, arena, gildie async** | `packs/web-games/async-rpg-loop-and-guilds-designer` |
| **Google Play (`API 36`, `12×14`), App Store, `Sign in with Apple`, `DMA`, `Capacitor/TWA`** | `packs/mobile/mobile-store-publishing` *(`--profile mobile` / `web-rpg-mobile`)* |
