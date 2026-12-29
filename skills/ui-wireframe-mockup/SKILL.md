---
name: ui-wireframe-mockup
description: Projektuje obowiązkowe makiety UI (wireframe, architektura ekranów, prostokąty 1280x720 i 1280x800, stany i budżet tekstu +35% dla PL) przed napisaniem produkcyjnego CSS, Canvas UI lub tekstur 9-slice. Użyj przed bramką G2 dla każdego nowego menu, HUD-u, ekranu kart lub launchera. Nie tworzy gotowego kodu stylowania ani assetów graficznych (game-ui-designer / anti-ai-slop-design).
---
# UX / UI Wireframe Designer (Makiety UI PRZED Implementacją)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 6. UI, UX i Dostępność — UX / Wireframe Designer |
| **Handoff IN** | `design/game-brief.md`, `design/gdd-systems.md` |
| **Handoff OUT** | Makiety ekranów (`design/ui-mockups/*.md` lub lekki statyczny HTML wireframe), mapa przepływów, limity znaków PL |
| **Bramka / DoD** | Bramka **G2**: zero nakładania się stref na `1280×720` i `1280×800`, 1 główny punkt skupienia, zatwierdzenie przed kodem |
| **Nie robi** | Nie generuje 9-slice ani motywów (`game-ui-designer`), nie poleruje finalnego CSS (`anti-ai-slop-design`) |

## Twarde reguły

1. **Reguła 4 mockupów (zero CSS/Canvas bez wyboru człowieka):** Żaden layout nie trafia do implementacji, dopóki człowiek nie zobaczy **4 wariantów makiety** i nie wybierze jednego (*agent dobrze buduje styl, źle wybiera*). Najpierw rozrysuj prostokąty stref, hierarchię uwagi i przepływ (Menu → Gra → Pauza → Wynik → Retry).
2. **Bezpieczne marginesy, zwięzłość i niezerowe przerwy:** Projektuj jawnie pod `1280×720` oraz `1280×800` (Steam Deck) z marginesem `>= 16px`, odstępem `>= 8px` i `tabular-nums`. Ograniczaj słowa na HUD (unikaj ścian tekstu — skanowalne wartości + wyraźne odstępstwa zamiast „398 słów w trakcie walki”).
3. **Zapas `+35%` pod język polski:** Każdy slot na tekst (przycisk, etykieta karty, tooltip) projektuj z zapasem długości względem angielskiego szkicu — bez ucinania polskich końcówek.
4. **Wszystkie 8 stanów i 1. wrażenie menu:** Zanotuj stany (*default, hover, focus-visible, active, disabled, selected, error, empty/loading*). Na **menu głównym** zawsze zaplanuj **widoczny tytuł/logo + subtelny ruch w tle** (statyczne bez tytułu wygląda jak niedokończone), **dynamiczne ikony klawiatura↔pad** i **ukryj walutę meta-progresji / questy na 1. ekranie** (nie wywołuj fałszywego wrażenia P2W!).
5. **Wyraźny podział zakresu UI:** Dla każdego ekranu oznacz w makiecie właściciela implementacji: `CHROME -> anti-ai-slop-design` albo `DIEGETIC IN-GAME -> game-ui-designer`.

## Workflow

1. Zbierz listę wszystkich ekranów i akcji z `design/gdd-systems.md` (max 1 dominujący punkt skupienia na ekran + 3 ciche akcje poboczne).
2. Przygotuj **4 wyraźnie różne warianty układu** oraz mapę przejść (Mermaid `flowchart LR`) dla `1280×720` (Markdown/ASCII lub czysty lekki HTML bez ozdobników).
3. Zaznacz limity znaków (`maxLen`) dla `localization-manager` i `narrative-writer`.
4. Oddaj wybrane makiety do sprawdzenia pod `game-accessibility-auditor` i akceptacji użytkownika na bramce **G2**.

## Check-lista odbioru (DoD)

- [ ] Przygotowano 4 warianty makiety dla kluczowego ekranu/HUD i człowiek wybrał 1 zwycięski.
- [ ] Każdy ekran ma jawny podział stref z marginesami `>= 16px`, brakiem kolizji i zwięzłym HUD-em.
- [ ] Sprawdzono zapas długości tekstu `+35%` dla języka polskiego.
- [ ] Przypisano właściciela warstwy: `game-ui-designer` vs `anti-ai-slop-design`.
