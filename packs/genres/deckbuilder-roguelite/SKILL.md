---
name: deckbuilder-roguelite
description: Pakiet gatunkowy dla karcianek deckbuilder/roguelite (niezmienniki stref kart, ekonomia draft/remove, tempo bossów, telegraphing intencji wroga, progi PEGI 2026). Ładuj wyłącznie w projektach karcianych.
---
# Genre Pack: Deckbuilder / Roguelite

| Pole | Wartość |
|---|---|
| **Pakiet** | `packs/genres/deckbuilder-roguelite` — Rozszerzenie gatunkowe |
| **Handoff IN** | `design/game-brief.md`, `design/gdd-systems.md` |
| **Handoff OUT** | Niezmienniki talii do testów *property*, krzywa nagród/usuwania kart, raport `sim_balance.py` |
| **Nie robi** | Nie zastępuje `game-ui-designer` ani `polish-editor-humanizer` / `english-editor-humanizer` |

## 1. Żelazne niezmienniki (testować `property-testem` >= 24 seedy!)
- **Zachowanie masy kart:** `deck + hand + discard + exiled == total_cards_owned` w **każdej** fazie tury (dobieranie, tasowanie, spalanie, tworzenie tokenów).
- **Unikalność instancji:** każda karta w runie ma unikalny `uid`; ulepszenie/usunięcie nie może skasować duplikatu o tej samej nazwie.
- **Zero *soft-locków*:** wyczerpanie `deck` przy pustym `discard` nie zawiesza tury; pełna ręka określa jawny wynik (blokada / odrzut / spadek na stos odrzuconych).

## 2. Czytelność, *telegraphing* i tempo runu
- **Karta zrozumiała w `< 1 s`:** koszt i typ w stałym rogu, **efekt liczbowy na przodzie** (`Zadaj 14 obr.` / `Deal 14 dmg.`), *flavor* osobno niżej (PL/EN po humanizerach!).
- **Intencja wroga zawsze jawna:** przed końcem tury gracz widzi typ i wartość akcji wroga (ikona + liczba — nigdy sam kolor!).
- **Ekonomia *deck thinning*:** projektuj usuwanie kart i synergie w Aktach 1 → 2 → 3 tak, żeby gracz nie kończył runu z losową talią 35 kart; każdy akt kończy testem synergię i obronę (*boss check*).

## 3. Balans i PEGI 2026
- Zasymuluj min. 3 strategie w `skills/economy-balancer/scripts/sim_balance.py` (*aggro*, *defensive*, *random*) — cel: *winrate* strategii losowej bliski `0–5%`, a rozsądnej *skilled* `35–65%` przed ostatnim bossem.
- **Ryzyko PEGI 2026:** płatne **za realne pieniądze** losowe paczki kart podnoszą próg do **`PEGI 16+`**. Draft w trakcie runu za walutę zdobywaną w grze **nie jest** *paid random item*.

## Check-lista odbioru (DoD)
- [ ] Niezmiennik stref kart i unikalności `uid` sprawdzony property-testem (`qa-formal-and-soak-tester`).
- [ ] Każda karta ma efekt liczbowy oddzielony od *flavor*, a intencja wroga jest jawna bez samego koloru.
- [ ] Raport `sim_balance.py` potwierdza brak trywialnej strategii wygrywającej w 100% lub martwych kart (`pick rate < 5%`).
