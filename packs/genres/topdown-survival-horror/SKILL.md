---
name: topdown-survival-horror
description: Pakiet gatunkowy dla gier top-down survival horror (ekonomia światła/amunicji, pętle korytarzy, krzywa napięcia i ciszy, uczciwy telegraphing w mroku, bezpieczeństwo fotosensytywności <= 3 Hz). Ładuj wyłącznie w projektach horroru.
---
# Genre Pack: Top-Down Survival Horror

| Pole | Wartość |
|---|---|
| **Pakiet** | `packs/genres/topdown-survival-horror` — Rozszerzenie gatunkowe |
| **Handoff IN** | `design/mood-dossier.md`, `audio/sound-direction.md`, `design/gdd-systems.md` |
| **Handoff OUT** | Krzywa zasobów i napięcia, spec widoczności/latarki, testy *fairness* i `<= 3 Hz` |
| **Nie robi** | Nie zastępuje `level-designer` (BFS) ani `vfx-and-shader-artist` |

## 1. Architektura napięcia i przestrzeni
- **Pętle zamiast ślepych kiszek:** Projektuj korytarze z co najmniej **2 drogami ucieczki** lub *choke pointami* świadomie kosztującymi zasób (`level-designer` + test BFS).
- **Krzywa *tension → release*:** Przeplataj wysokie napięcie bezpiecznymi pokojami (*save room*, cisza, miękkie ciepłe światło) — ciągły hałas przez 30 minut znieczula gracza!
- **Dźwięk > *jumpscare*:** Tanie *jumpscare* na pełnej głośności niszczą klimat i dostępność; używaj `audio-and-pacing-mood-curator` (odgłosy zza ściany, cisza przed atakiem, panorama 2D).

## 2. Zasoby, widoczność i uczciwość w mroku
- **Ekonomia strachu:** Światło (bateria/zapałki), amunicja i leczenie muszą zmuszać do decyzji **walka vs ucieczka** — zasymuluj, żeby gracz nie utknął bez żadnego sposobu przejścia (*no soft-lock*!).
- **Czytelność pomimo ciemności:** Podłoga ciemna, ściany nieco jaśniejsze u góry, zagrożenia i postać gracza czytelne przez stożek światła / *rim light* (`check_saturation_as_drawn.py` w trybie nocnym!).
- **Fotosensytywność i głośność:** Migoczące lampy, alarmy i błyski wystrzałów **bezwzględnie `<= 3 Hz`** (`game-accessibility-auditor`); brak nagłych skoków ponad `0 dBFS` (`analyze_audio.py`).

## Check-lista odbioru (DoD)
- [ ] Brak *soft-locku* przy zerowej amunicji/baterii (możliwa ucieczka, ominięcie lub zasób awaryjny).
- [ ] Każda główna strefa ma pętlę/drogę ucieczki oraz bezpieczny punkt oddechu (*release*).
- [ ] Zweryfikowano czytelność w nocy (`playtest-visual-reviewer`) oraz limity `<= 3 Hz` i `0` clippingu audio.
