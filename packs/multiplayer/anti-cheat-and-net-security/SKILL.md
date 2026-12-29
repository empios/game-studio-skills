---
name: anti-cheat-and-net-security
description: "Moduł Multiplayer — Anti-Cheat, Network Security & Safety Gate: wymusza zasadę zero-trust wobec klienta (walidacja HP/dmg/waluty/pozycji), podpisane tokeny sesji, rate limiting, wykrywanie anomalii oraz wymogi report/block/mute i PEGI 18+ przy otwartym czacie."
---
# Anti-Cheat, Network Security & Safety (Moduł Multiplayer)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/multiplayer` — Bezpieczeństwo Sieciowe & Anti-Cheat |
| **Handoff IN** | Protokół pakietów z `multiplayer-games`, API z `backend-matchmaking-and-servers`, ocena prawna `compliance-and-rating-officer` |
| **Handoff OUT** | Lista *threat model*, reguły walidacji serwerowej, *rate limits*, detektory anomalii, specyfikacja `report/block/mute` |
| **Bramka / DoD** | Bramka **G4–G6**: `0` krytycznych pól przyjmowanych ślepo od klienta, szyfrowany ruch, gotowy plan PEGI 2026 / DSA dla czatu i UGC |
| **Nie robi** | Nie buduje całego działu ludzkiej moderacji (`packs/aaa/trust-safety-and-player-support`) ani fizyki netcode (`multiplayer-games`) |

## Twarde reguły

1. **Klient jest niezaufany (*server owns truth*):** Nigdy nie przyjmuj od klienta końcowego `hp`, `dmg`, `gold`, wyniku rankingu, teleportów ani trafienia bez walidacji na serwerze (*hit-window*, zasięg, linia wzroku, *cooldown*).
2. **Zapobieganie > wykrywanie inwazyjne:** Najpierw wytnij luki architektoniczne, dodaj podpisane tokeny sesji, *rate limits* i *sanity checks* prędkości/szybkostrzelności/ekonomii. Nie dodawaj kernelowego anti-cheatu bez budżetu i audytu prawnego.
3. **Otwarty czat, głos i UGC = konsekwencje prawne!** Brak ograniczeń komunikacji podnosi kategorię do **PEGI `18+`** i uruchamia obowiązki DSA UE / ochrony nieletnich. Wdróż co najmniej: `report`, `block`, `mute`, limity spamu i *safe preset chat* jako opcję.
4. **Higiena kryptograficzna i prywatności:** Szyfruj ruch, nie loguj haseł/tokenów ani wrażliwych danych graczy; oznacz pola wymagane w polityce prywatności (`compliance-and-rating-officer`).

## Workflow

1. Przygotuj *threat model* (`speedhack`, `damage spoof`, `dupe`, `DDoS/flood`, `replay attack`, `chat abuse`).
2. Dopisz twarde asercje serwerowe i limity pakietów/zapytań per połączenie.
3. Zweryfikuj obecność `report / block / mute` dla każdego kanału komunikacji i tabel wyników.
4. Przekaż scenariusze nadużyć do `network-qa-and-soak-tester` i aktualizację PEGI/RODO do `compliance-and-rating-officer`.

## Check-lista odbioru (DoD)

- [ ] Zero ślepej akceptacji `hp/dmg/currency/position/score` od klienta; podpisane tokeny i *rate limits* aktywne.
- [ ] *Threat model* przetestowany celowo zmutowanymi pakietami (fuzz/spoof test).
- [ ] Dla czatu/UGC/rankingu gotowe `report/block/mute` oraz weryfikacja PEGI `18+` / RODO.
