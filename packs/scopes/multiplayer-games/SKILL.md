---
name: multiplayer-games
description: Pakiet kontekstowy dla gier co-op, PvP, sieciowych i z tabelami wyników. Dodaje rolę specjalisty od multiplayer-games: architektura server-authoritative vs P2P/Relay, client prediction i reconciliation, lag compensation/rollback, determinizm i wykrywanie desyncu, matchmaking/lobby/reconnect, serwery dedykowane (Docker), bezpieczeństwo i anti-cheat oraz wymogi moderacji/PEGI 18+. Ładuj wyłącznie dla projektów sieciowych (profile multiplayer/aaa).
---
# Multiplayer Games Specialist (Netcode / Backend / Anti-Cheat / Safety)

> **Pakiet opcjonalny:** ładuj przez `--packs scopes/multiplayer-games` lub `--profile multiplayer` tylko wtedy, gdy `design/game-brief.md` wymaga rozgrywki sieciowej, co-op, PvP lub rankingów online.

## 1. Wybór architektury sieciowej (przed kodowaniem!)
| Model | Kiedy wybrać | Ryzyko główne |
|---|---|---|
| **P2P + Relay** (np. Steamworks Relay / NAT traversal) | Co-op 2–4 znajomych bez konkurencyjnego PvP | Host advantage, oszustwa po stronie hosta |
| **Dedicated Authoritative Server** | PvP, rankingi, ekonomia współdzielona, > 4 graczy | Koszt infrastruktury, *cold start*, DDoS |
| **Rollback Netcode** (deterministyczna symulacja!) | Bijatyki, szybkie akcje 1v1 / arena | Wymaga 100% determinizmu (`fixed-timestep`, brak losowego `float`!) |
| **Lockstep / Deterministic State Sync** | Strategie RTS / turowe | Najmniejszy ruch sieciowy, ale każdy *desync* psuje mecz |

## 2. Twarde zasady inżynierii sieciowej
1. **Klient jest niezaufany (*server owns truth*):** Nigdy nie przyjmuj od klienta wartości `hp`, `dmg`, `gold`, pozycji teleportu ani trafienia bez walidacji na serwerze (*rate limits*, *sanity checks*, *hit-window validation*).
2. **Responsywność pomimo pingu:** Rozdziel logikę od interpolacji wizualnej: *client-side prediction*, *server reconciliation*, *entity interpolation* (`~100 ms` bufora) oraz *lag compensation* (z twardym limitem cofnięcia czasu, np. `<= 200 ms`, żeby nie faworyzować ekstremalnego lagu!).
3. **Kontrola *desyncu*:** Używaj `ReplayTape` i okresowego hash-checku stanu symulacji co `N` ticków (szczególnie w *rollback/lockstep*) — zapisuj dokładny `tick` i `seed`, aby odtworzyć rozjazd lokalnie.
4. **Odporność na awarie sieci:** Przetestuj sztucznie: `packet loss 5–10%`, `latency 150–250 ms`, `jitter`, nagłe rozłączenie i **powrót do meczu (*reconnect*)**, migrację hosta i utratę pakietu w momencie zmiany rundy/fazy.
5. **Budżet przepustowości i skalowanie:** Konteneryzuj serwer dedykowany (`Docker`, stateless lobby vs stateful room server), używaj *delta snapshots* i kwantyzacji kątów/pozycji; zmierz `bytes/s/client` i `tick-time p99`.

## 3. Bezpieczeństwo, Anti-Cheat, RODO i PEGI 2026
- **Zapobieganie > wykrywanie:** Walidacja autorytatywna + podpisane sesje/tokeny + limity częstotliwości zapytań + telemetria anomalii (*speed/fire-rate/economy*).
- **Otwarty czat / UGC / głos = konsekwencje prawne!** Wprowadź raportowanie, blokowanie, mutowanie i moderację — nieograniczona komunikacja podnosi próg do **PEGI `18+`** i uruchamia obowiązki DSA UE / ochrony nieletnich (`compliance-and-rating-officer`).
- **Ochrona prywatności:** Nigdy nie ujawniaj bezpośredniego IP graczy (stosuj *relay*), szyfruj ruch i opisz przechowywane dane sesji w polityce prywatności.

## 4. Check-lista odbioru (DoD)
- [ ] Jawny wybór modelu (`P2P+Relay` / `Authoritative` / `Rollback` / `Lockstep`) zapisany w ADR (`engine-architect`).
- [ ] Zero ufania klientowi w krytycznych wartościach (HP/obrażenia/waluta/ranking).
- [ ] Test sieciowy zaliczony przy `150 ms` pingu, `5%` straty pakietów, *disconnect/reconnect* i 2 instancjach naraz.
- [ ] Jeśli jest czat/UGC/ranking: gotowe `report/block/mute`, anti-cheat limity i weryfikacja PEGI/RODO.
