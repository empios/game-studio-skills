---
name: blender-3d-mockup
description: Buduje obowiązkowe makiety 3D (greybox/blockout) w Blenderze 4.2+/4.5 LTS/5.x przez powtarzalne skrypty Python bpy uruchamiane headless, renderując clay, sylwetkę i turntable w skali metrycznej. Użyj zawsze przed modelowaniem docelowym, retopo, UV lub zakupem/generacją tekstur 3D (bramka G2). Nie robi retopologii, wypalania map ani eksportu produkcyjnego GLB (blender-3d-production).
---
# Blender 3D Mockup / Blockout Artist (Obowiązkowe Makiety 3D)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 4. Dział 3D — Blender Blockout Artist |
| **Handoff IN** | `design/game-brief.md`, wymiary w metrach, opcjonalne referencje 2D / Nano Banana |
| **Handoff OUT** | Plik `*.blend`, odtwarzalny skrypt `build/01_blockout.py`, rendery `clay`, `silhouette`, `turntable` |
| **Bramka / DoD** | Bramka **G2**: sylwetka czytelna z kamery gry bez tekstur, skala potwierdzona linijką 2 m |
| **Nie robi** | Nie robi retopo, UV, bake'u ani końcowego eksportu GLB (`blender-3d-production`) |

## Twarde reguły

1. **Makieta 3D zawsze w Blenderze, nigdy „na oko” w kodzie silnika:** Najpierw prosty *blockout* głównych brył w `blender-3d-mockup`, dopiero po **G2** produkcja.
2. **Odtwarzalne skrypty `bpy`:** Każdą scenę zapisuj jako skrypt w `3d/<asset>/build/01_blockout.py` na bazie `scripts/blockout_template.py`. Uruchamiaj headless: `blender --background --python <script> -- --out <dir>`.
3. **Jedna skala i kolekcje:** `1 unit = 1 m`, oś `+Z` w górę, człowiek referencyjny / linijka `2.0 m` w kolekcji `REF`. Używaj stałych kolekcji: `REF`, `BLOCKOUT`, `LOW`, `COLLISION`, `SOCKETS`.
4. **Sylwetka, najprostszy widok i jeden prop naraz:** Buduj **po jednym propie/module naraz** i porównuj do zatwierdzonego konceptu. Ustaw pivoty i stawy od razu; obiekt musi być rozpoznawalny w **czarnej sylwetce**, *clay* i **w najprostszym widoku bez obrysu/cel-shadingu** (grube kontury ukrywają nawet `15 m` lewitujących szpar!).
5. **Render jest dowodem:** Viewport to nie dowód — zawsze generuj i oglądaj pliki PNG (`clay_front`, `clay_3q`, `silhouette`, `turntable_00..07`). Na serwerze Linux bez GPU użyj fallbacku `--engine CYCLES` (CPU).

## Workflow

1. Sprawdź instalację Blendera (`which blender` lub `$BLENDER_BIN`) oraz uwagi kompatybilności w [`references/blender-notes.md`](references/blender-notes.md).
2. Zbierz wymiary w metrach (oznaczone `# brief` lub `# inferred` — bez zgadywania niewidocznych tyłów).
3. Skopiuj `scripts/blockout_template.py` do projektu i zbuduj główne bryły (oddzielne obiekty dla części ruchomych: drzwi, ramiona, koła, broń).
4. Wyrenderuj *clay*, sylwetkę (bez obrysu!) oraz 8-klatkowy *turntable* (dla kilku assetów: lineup obok siebie na gruncie w tej samej skali!).
5. Obejrzyj rendery, popraw proporcje i przekaż pakiet do `art-director` / bramki **G2** (przed `blender-3d-production`).

## Check-lista odbioru (DoD)

- [ ] Plik `.blend` + powtarzalny skrypt `01_blockout.py` uruchamiający się bez błędów.
- [ ] Potwierdzona skala metryczna (`REF` ruler `2.0 m`), pivoty i brak szpar w widoku bez obrysu.
- [ ] Wygenerowano i sprawdzono rendery `clay`, `silhouette` oraz `turntable` (lub lineup).
- [ ] Zatwierdzenie `art-director` / użytkownika na bramce **G2** przed startem `blender-3d-production`.
