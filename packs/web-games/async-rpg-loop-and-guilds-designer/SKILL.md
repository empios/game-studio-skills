---
name: async-rpg-loop-and-guilds-designer
description: "Pakiet gier via WWW (styl sfgame): projektuje krótką pętlę sesji (2-5 min: karczma/misje złoto vs XP vs czas, warta, arena/Elo, lochy, wieża, gildie i asynchroniczne wojny gildii), progresję ekwipunku (paper-doll, jakość sklepu vs poziom, losowanie bez frustrującej ściany), eventy weekendowe oraz uczciwą monetyzację zgodną z PEGI 2026 i zakazem dark patterns UE."
---
# Async Browser RPG Loop, Economy & Guilds Designer (`sfgame`-like)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/web-games` — Design Pętli, Ekonomii i Gildii (*via WWW*) |
| **Handoff IN** | `design/game-brief.md`, `design/mood-dossier.md`, wymogi prawne `compliance-and-rating-officer` |
| **Handoff OUT** | `design/async-rpg-spec.md` (dzienna pętla `2–5 min`, krzywa XP/kosztów, tabele misji/lochu/sklepu/gildii, kalendarz eventów), symulacje `sim_balance.py` |
| **Bramka / DoD** | Bramka **G1–G5**: brak martwych stref (*walls*) w dniach `1–30`, zdrowy stosunek F2P do płatnego konta, `0` *dark patterns*, przetestowany balans *early/mid/end-game* |
| **Nie robi** | Nie koduje backendu/DB/CSRF (`via-www-game-architect`), nie tworzy grafik *paper-doll* (`character-and-animation-2d-artist` / `game-ui-designer`) |

## Twarde reguły

1. **Pętla sesji `2–5 min` bez przymusu siedzenia non-stop:**
   - **Rano/przerwa:** odbierz wartę / wynik wojny gildii → wybierz 1 z 3 misji (jawny kompromis: **najwięcej złota vs najwięcej XP vs najkrótszy czas / szansa na item**) → 1 próba w lochu → 1 walka na arenie → ustaw nową wartę przed wyjściem.
   - **Pierwsze 5 minut (FTUE):** gracz musi zaliczyć 1 misję, 1 ulepszenie statystyki/eq i 1 walkę w ciągu **120 s**, bez długiej ściany tutoriala!
2. **Krzywa progresji bez „betonowej ściany”:**
   - Używaj jawnych wzorów (`cost(stat)`, `xp_to_next(level)`, `item_power(level, rarity)`) i zasymuluj tempo rozwoju dla **dnia 1, 7, 30 i 90** (`economy-balancer` / `sim_balance.py`) — osobno dla gracza **F2P (15 min/dzień)** i **aktywnego/płatnego**.
   - **Bezpieczne losowanie (*bad-luck protection*):** jeśli sklep lub loch losuje ekwipunek, dodaj gwarancję / *pity* oraz widoczną różnicę statystyk (`▲ +12 Siły / ▼ -4 Wytrz.`) w tooltipie porównawczym!
3. **Społeczność asynchroniczna = serce gry *via WWW*:**
   - **Gildie:** wspólny skarbiec/rozbudowa (*bonus % XP / % złota*), asynchroniczny zapis na wojnę/rajd (nikt nie musi być online o tej samej godzinie!), tablica ogłoszeń i prosty czat (z **`report/block/mute`** i audytem PEGI `18+` jeśli otwarty czat!).
   - **Ranking (Hall of Fame):** filtruj po lidze/poziomie i pokazuj cele w zasięgu ręki (*„gracz 3 miejsca wyżej”*), nie tylko top-1 z niedoścignioną przepaścią.
4. **Higiena monetyzacji, FOMO i PEGI 2026:**
   - **Zero *pay-to-win wall* psującego F2P** — jeśli jest waluta premium (jak grzybki), jasno pokaż cenę w PLN/EUR, prawdopodobieństwa dropów i nie rób fałszywych liczników FOMO!
   - **Świadomość progów PEGI 2026:** płatne skrzynki / koła fortuny / losowe przedmioty za pieniądze → **`PEGI 16+`**; *daily quests* z karą za pominięcie dnia lub presja FOMO → **`PEGI 12+`**. Wszystko zatwierdza `compliance-and-rating-officer`.
5. **Własna tożsamość zamiast klona 1:1:**
   - Użyj `genre-mood-director`, żeby nadać grze **świeży klimat, nazwy, klasy i humor** (nie kopiuj 1:1 *shakes-and-fidgetowych* karczm, grzybków, krasnoludów i grafik!).

## Workflow

1. Zdefiniuj unikalny świat/klasy (z `genre-mood-director`), 4–6 głównych statystyk oraz 3–4 główne źródła i odpływy złota (*faucets & sinks*).
2. Rozpisz dokładną pętlę `FTUE (0–5 min)` oraz dzienną rutynę (`Day 1`, `Day 7`, `Day 30`).
3. Zaprojektuj reguły **Arena/Elo**, **Lochy/Bossy**, **Gildie/Rajdy asynchroniczne**, modularny wygląd postaci ([`references/paper-doll-2d-spec.md`](references/paper-doll-2d-spec.md)) oraz **rotację eventów weekendowych** (XP / złoto / drop / sezon — przez *remote config* bez restartu!).
4. Zasymuluj `sim_balance.py` dla 3 profili graczy (`casual F2P`, `hardcore F2P`, `paying`) i przekaż specyfikację do `via-www-game-architect`, `ui-wireframe-mockup` i `compliance-and-rating-officer`.

## Check-lista odbioru (DoD)

- [ ] Opisana pełna pętla `2–5 min`, `FTUE < 120 s` oraz jawny kompromis misji (`złoto vs XP vs czas/item`).
- [ ] Wzory XP, kosztów statystyk, sklepów i lochów zasymulowane na `D1 / D7 / D30 / D90` dla `F2P` vs `paying`.
- [ ] Gildie i arena działają w 100% **asynchronicznie**; czat ma `report/block/mute` (jeśli istnieje).
- [ ] Przejrzysta monetyzacja bez *dark patterns*, przegląd **PEGI 2026** i unikalny klimat bez kopiowania `sfgame` 1:1.
