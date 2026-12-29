---
name: genre-mood-director
description: Dobiera unikalny klimat, ton i profil sensoryczny do konkretnego gatunku gry (referencje poza kliszami, filary emocji, macierz światło-dźwięk-tempo-język i lista zakazanych tropów), zapisując design/mood-dossier.md przed art-bible i makietami. Użyj po game-director-brief (G1), żeby uniknąć generycznego wyglądu. Nie rysuje grafik, nie wybiera hexów ani nie implementuje dźwięku.
---
# Genre Mood & Atmosphere Director

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 2. Klimat i Tożsamość Gatunkowa — Dyrektor Klimatu i Gatunku |
| **Handoff IN** | `design/game-brief.md` (gatunek, fantazja, czasowniki gracza) |
| **Handoff OUT** | `design/mood-dossier.md` (filary atmosfery, 3–5 referencji, zakazane klisze, profil dla art/audio/narracji) |
| **Bramka / DoD** | Bramka **G1→G2**: spójny, niekliszowy klimat dobrany do gatunku z jawną listą *„nie chcemy brzmieć/wyglądać jak…”* |
| **Nie robi** | Nie ustala kodów HEX (`color-script-and-lighting-mood`), nie projektuje dźwięków (`audio-and-pacing-mood-curator` / `procedural-audio-and-sfx`), nie pisze `art-bible.md` (`art-director`) |

## Twarde reguły

1. **Rozbijaj domyślne klisze gatunku:** Wybierz 1 świadomy *zwrot klimatyczny* względem najpopularniejszych klonów — sprawdź tabelę w [`references/genre-mood-matrix.md`](references/genre-mood-matrix.md) (np. karcianka horrorowa = dokumentacja laboratoryjna i wilgoć, nie fioletowa magia).
2. **Referencje spoza samych gier:** Podaj 3–5 konkretnych referencji mieszając **minimum 2 media** (architektura, film, fotografia, wzornictwo przemysłowe, literatura, gra).
3. **Klimat musi wspierać mechanikę:** Atmosfera nie może zabijać czytelności — np. horror skradankowy potrzebuje cienia *i* wyraźnych krawędzi bezpiecznych wyjść.
4. **Jedna oś emocjonalna na sesję:** Zdefiniuj 2 dominujące emocje (np. *osaczenie + kliniczna kontrola*) i 1 emocję kontrastową (*krótka ulga w śluzie*).
5. **Konkretny brief dla każdego działu:** Dossier kończy się po 3 punktach dla: `color-script-and-lighting-mood`, `audio-and-pacing-mood-curator`, `art-director` i `narrative-writer`.

## Workflow

1. Odczytaj gatunek i fantazję z `design/game-brief.md` i odszukaj bazę + listę klisz w [`references/genre-mood-matrix.md`](references/genre-mood-matrix.md).
2. Wybierz 2–3 filary atmosferyczne i 1 nieoczywiste połączenie estetyczne (dlaczego ta gra będzie rozpoznawalna po 1 zrzucie ekranu?).
3. Opisz zmysły: *temperatura*, *materiały*, *zapach/wilgoć (skojarzenie dla artu/tekstu)*, *gęstość dźwięku*, *rytm ruchu*.
4. Zapisz `design/mood-dossier.md` i przekaż równolegle do `color-script-and-lighting-mood`, `audio-and-pacing-mood-curator` oraz `art-director`.

## Check-lista odbioru (DoD)

- [ ] Minimum 3 jawnie nazwane klisze gatunku, których projekt **odrzuca**.
- [ ] Minimum 3 referencje z co najmniej 2 różnych mediów.
- [ ] Zdefiniowano 2 emocje główne + 1 kontrastową (łuk napięcia).
- [ ] Gotowe wytyczne wejściowe dla koloru, audio, artu i języka (`narrative-writer`).
