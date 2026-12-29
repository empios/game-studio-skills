---
name: color-script-and-lighting-mood
description: Tłumaczy design/mood-dossier.md na color script (oś barw i jasności przez akty/biomy/stany napięcia), hierarchię wartości figura-tło, temperaturę światła i zwalidowane palety HEX (WCAG). Użyj po genre-mood-director przed art-bible i shaderami. Nie generuje obrazków (concept-gen-subscription) i nie pisze CSS UI (game-ui-designer).
---
# Color Script & Lighting Mood Artist

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 2. Klimat i Tożsamość Gatunkowa — Color Script & Lighting Mood Artist |
| **Handoff IN** | `design/mood-dossier.md`, łuk napięcia z `design/game-brief.md` |
| **Handoff OUT** | `art/color-script.md` (sekwencja scen/biomów, wartości jasności, temperatura światła, palety HEX + proporcje `70/20/10`) |
| **Bramka / DoD** | Czytelny podział wartości w skali szarości (tło / środek / aktywny plan), kontrast dla kluczowych barw sprawdzony |
| **Nie robi** | Nie generuje grafik (`concept-gen-subscription`), nie pisze shaderów (`vfx-and-shader-artist`), nie wdraża CSS (`game-ui-designer`) |

## Twarde reguły

1. **Najpierw wartość (jasność), potem barwa:** Zanim wybierzesz odcień, ustal 3 pasma jasności: *tło* (niski kontrast), *architektura/środek* (średni), *gracz/wrogowie/pociski/interakcja* (najwyższy kontrast lokalny).
2. **Spójny łuk barwny (*color script*):** Zmapuj zmiany palety między fazami gry (np. `Start / bezpieczna śluza` → `Eksploracja` → `Wyłom / alarm` → `Boss` → `Zwycięstwo/Porażka`).
3. **Temperatura światła niesie informację:** Oddzielaj źródło chłodne (otoczenie/lód/beton) od ciepłego/ostrego (bezpieczny punkt, ogień, cel, zagrożenie).
4. **Proporcja `70 / 20 / 10` i brak fioletowych plam:** Dominują neutralne, lekko przygaszone barwy; maksymalnie `10%` ekranu dostaje silne nasycenie.
5. **Bez pułapki daltonizmu:** Nie opieraj jedynego rozróżnienia (sojusznik vs wróg, leczenie vs trucizna) wyłącznie na parze czerwony/zielony bez kontrastu jasności i kształtu.

## Workflow

1. Odczytaj filary i referencje z `design/mood-dossier.md`.
2. Zbuduj tabelę *color script*: każda faza/biom dostaje `tło HEX`, `midground HEX`, `kluczowe światło`, `akcent zagrożenia`, `gęstość mgły` i opis emocji.
3. Sprawdź kontrast tekstów/akcentów na planowanym tle przez `game-accessibility-auditor/scripts/check_contrast.py`.
4. Zapisz `art/color-script.md` i przekaż do `art-director`, `mockup-2d-artist` oraz `vfx-and-shader-artist`.

## Check-lista odbioru (DoD)

- [ ] Każda scena/faza napięcia ma jawny opis jasności, temperatury światła i palety HEX.
- [ ] Wyraźna separacja `tło / architektura / gracz i zagrożenia` (działa w skali szarości).
- [ ] Zero nieuzasadnionej tęczy kolorów (`<= 10%` żywego akcentu).
- [ ] Kontrast par tekstowych sprawdzony i przekazany do `art-director`.
