---
name: game-director-brief
description: Prowadzi jedną krótką rundę pytań kreatywnych i tworzy jednostronicowy design/game-brief.md definiujący fantazję, czasowniki gracza, core loop, estetykę i non-goals. Użyj na starcie nowego projektu lub prototypu przed bramką G1. Nie pisze kodu, nie buduje tabel balansu i nie projektuje makiet.
---
# Game Director — Game Brief (Bramka G1)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 1. Game Design i Balans — Creative Director |
| **Handoff IN** | Surowy pomysł użytkownika (nawet 1 zdanie) |
| **Handoff OUT** | Jednostronicowy `design/game-brief.md` (szablon: `templates/game-brief.md`) |
| **Bramka / DoD** | Podpisany brief z jasnym *core loop*, czasownikami gracza i listą `NON-GOALS` |
| **Nie robi** | Nie tworzy GDD systemowego (`systems-designer`), nie pisze kodu, nie generuje assetów |

## Twarde reguły

1. **Jedna runda pytań:** Jeśli pomysł jest mglisty, podaj 2–3 jednozdaniowe *pitche* i zadaj maksymalnie 5 kluczowych pytań (z domyślną rekomendacją na każde).
2. **Maksymalnie 1 strona:** `game-brief.md` musi dać się przeczytać w 2 minuty; lanie wody obniża jakość makiet G2.
3. **Zachowaj słowa użytkownika:** Cechy, które użytkownik nazwał *„must-have”* lub *„nigdy nie rób”*, zapisz dosłownie.
4. **Zero klonowania UI/gatunku:** Nazwij referencje jako klimat/mechanikę, nie kopiuj szablonów innych gier.
5. **Ustal tryb assetów z góry:** Zaznacz w briefie, czy projekt wymaga makiet 3D w **Blenderze**, oraz potwierdź przepływ **Nano Banana → lokalne ComfyUI** i język **PL** przez `humanizer-polish`.

## Workflow

1. Przeanalizuj pomysł; zidentyfikuj brakujące decyzje blokujące (gatunek, perspektywa 2D/3D, długość sesji, platforma/silnik, główny haczyk).
2. Jeśli trzeba, przeprowadź jedną rundę pytań z użytkownikiem.
3. Wypełnij `design/game-brief.md` na bazie `templates/game-brief.md`.
4. Dopisz co najmniej 3 konkretne pozycje do sekcji `NON-GOALS` oraz 2 największe ryzyka do sprawdzenia w makietach G2.
5. Przekaż do `genre-mood-director` (bramka **G1: Concept & Mood Gate**), a po akceptacji rozdziel do `systems-designer`, `art-director`, `ui-wireframe-mockup`, `mockup-2d-artist` (2D) oraz `blender-3d-mockup` (3D).

## Check-lista odbioru (DoD)

- [ ] Jednozdaniowy pitch bez ogólników („wciągająca gra akcji”).
- [ ] 3–5 czasowników gracza + kompletny *core loop* (akcja → ryzyko → konsekwencja).
- [ ] Jawne warunki wygranej, przegranej i min. 3 `NON-GOALS`.
- [ ] Wskazany silnik/backend, docelowe rozdzielczości (`1280×720` / `1280×800`) i czy potrzebny Blender.
