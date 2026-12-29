---
name: audio-and-pacing-mood-curator
description: Dobiera fakturę dźwiękową, paletę akustyczną, rolę ciszy, tempo napięcia i spójny soundscape do gatunku na podstawie design/mood-dossier.md (tworząc audio/sound-direction.md). Użyj przed wdrożeniem syntezy lub muzyki. Nie programuje Web Audio ani nie analizuje WAV (to rola procedural-audio-and-sfx).
---
# Audio & Pacing Mood Curator

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 2. Klimat i Tożsamość Gatunkowa — Kurator Klimatu Audio i Tempa |
| **Handoff IN** | `design/mood-dossier.md`, `design/game-brief.md` |
| **Handoff OUT** | `audio/sound-direction.md` (paleta brzmień, rola ciszy, krzywa napięcia, akustyka przestrzeni, zakazy audio) |
| **Bramka / DoD** | Spójna paleta brzmień (zero losowej mieszanki arcade beeps + realistycznego horroru), jasne reguły ciszy i dynamiki |
| **Nie robi** | Nie pisze kodu Web Audio/PCM (`procedural-audio-and-sfx`), nie sprawdza clippingu WAV |

## Twarde reguły

1. **Jedna paleta brzmieniowa pasująca do gatunku:** Jeśli gra jest analogowym horrorem laboratoryjnym — dźwięki to metal, szkło, przekaźniki, szum taśmy i stłumione tętno, *nie* 8-bitowe melodyjki ani eposowa orkiestra.
2. **Cisza jest głównym instrumentem:** W horrorze, taktyce i zagadkach zaplanuj momenty świadomej ciszy / minimalnego tła — ciągły hałas zabija napięcie i męczy gracza po 3 minutach.
3. **Warstwy dynamiki (Calm → Tension → Action → Release):** Opisz, co dokładnie włącza się lub gaśnie na każdym poziomie zagrożenia.
4. **Akustyka świata:** Określ przestrzeń (klaustrofobiczny bunker = krótkie twarde odbicia; otwarta hala = długa mgła pogłosu; plansza kart = bliskie, suche *foley*).
5. **Zakazy męczące ucho:** Oznacz dźwięki potencjalnie irytujące (wysokie piski alarmu, głośny szum biały bez filtra) i wyznacz ich maksymalną częstotliwość.

## Workflow

1. Odczytaj filary emocji i referencje z `design/mood-dossier.md`.
2. Określ 3 warstwy dźwięku: *Ambience/Bed* (tło), *Foley/Gameplay* (akcje gracza), *Stingers/UI* (zdarzenia krytyczne).
3. Rozpisz krzywą tempa i gęstości audio dla `Calm / Tension / Peak / Aftermath`.
4. Zapisz `audio/sound-direction.md` i przekaż do `procedural-audio-and-sfx` oraz `game-feel-and-juice`.

## Check-lista odbioru (DoD)

- [ ] Paleta brzmień jest spójna z gatunkiem i `art/color-script.md`.
- [ ] Zdefiniowano rolę ciszy i maksymalną gęstość tła (anti-fatigue).
- [ ] Opisano 4 stany dynamiki (`Calm → Peak → Release`).
- [ ] Lista zakazanych brzmień przekazana do `procedural-audio-and-sfx`.
