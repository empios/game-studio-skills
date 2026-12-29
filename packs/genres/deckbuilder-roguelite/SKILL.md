---
name: deckbuilder-roguelite
description: Pakiet gatunkowy dla karcianek deckbuilder/roguelite (niezmienniki stref kart, ekonomia draft/remove, tempo bossów, telegraphing intencji wroga). Ładuj wyłącznie w projektach karcianych.
---
# Genre Pack: Deckbuilder / Roguelite

- **Żelazny niezmiennik kart:** `deck + hand + discard + exiled == total_cards_owned` oraz unikalność `uid` każdej instancji karty (sprawdzane property-testem!).
- **Ryzyko PEGI 2026:** Unikaj *płatnych za realne pieniądze* losowych paczek kart (inaczej **PEGI 16+**). Draft w trakcie runu za walutę wewnątrz gry nie jest *paid random item*.
- **Czytelność karty:** Koszt i typ w stałym rogu, najpierw twarda mechanika (`Zadaj 14 obr.`), krótki *flavor* niżej (PL zawsze przez `polish-editor-humanizer`).
- **Tempo runu:** Projektuj nagrody i usuwanie kart (*deck thinning*) tak, by deck w akcie 2–3 miał synergie, a nie tylko losowe 30 kart. Intencja wroga (*telegraphing*) zawsze widoczna przed zakończeniem tury gracza.
- **Balans:** Użyj `economy-balancer/scripts/sim_balance.py` (min. strategie *aggro / defensive / random*).
