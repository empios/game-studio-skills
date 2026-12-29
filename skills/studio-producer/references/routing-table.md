# Tabela Routingu Studia (`studio-producer`)

| Typ zadania / sygnał w prośbie | Wywołaj skill (max 1–3 naraz) |
|---|---|
| Nowy pomysł, pitch, zakres pierwszej wersji | `game-director-brief` → `scope-and-change-controller` |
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
| Lore, dialogi, opisy kart, tekst strony sklepowej | `narrative-writer` → `polish-editor-humanizer` / `english-editor-humanizer` |
| Klucze JSON/CSV, PL/EN, liczebniki, glosariusz | `localization-manager` → `polish-editor-humanizer` / `english-editor-humanizer` |
| Dowolna redakcja polskiego tekstu bez zmiany sensu | `polish-editor-humanizer` |
| Dowolna redakcja angielskiego tekstu bez zmiany sensu | `english-editor-humanizer` |
| Testy unit, `std.Tape`, `pkg/verify`, soak test, bugi | `qa-formal-and-soak-tester` |
| Przejazd w przeglądarce, zrzuty ekranu, błędy konsoli | `playtest-visual-reviewer` |
| Steam/itch checklist, tagi, GIF, trailer | `release-and-trailer-producer` |
| **Discord, devlogi, lista `200–400` twórców, press pitch, recenzje** | `community-pr-and-creator-manager` *(PL/EN humanizer!)* |
| **Telemetria RODO (`<= 20` zdarzeń), lejek FTUE, hotfix *Day-1/Week-1*** | `telemetry-and-postlaunch-analyst` *(G4–postlaunch)* |
| PEGI 2026, Steam AI Disclosure, RODO, licencje OSS | `compliance-and-rating-officer` |
| **Multiplayer, co-op, PvP, netcode, rollback, anti-cheat, serwery** | `packs/scopes/multiplayer-games` *(`--profile multiplayer`)* |
| **Skala AA: ArtOps, lighting, 3D biome, questy, combat, kamera, UXR** | `packs/scopes/aa-production` *(`--profile aa`)* |
| **Skala AAA: cert konsol, LQA CJK/RTL, VO, LiveOps, BizDev/IP, mocap** | `packs/scopes/aaa-global-and-bizdev` *(`--profile aaa`)* |
