---
name: multiplayer-games
description: "Moduł Multiplayer — Lead Netcode & Architecture Specialist: dobiera architekturę sieciową (P2P+Relay vs Authoritative Server vs Rollback vs Lockstep), projektuje client prediction/reconciliation/interpolację, lag compensation (<= 200 ms), determinizm oraz wykrywanie desyncu przez ReplayTape hash."
---
# Lead Netcode & Multiplayer Architect (Moduł Multiplayer)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/multiplayer` — Architektura Sieciowa & Netcode |
| **Handoff IN** | `design/game-brief.md` (liczba graczy, co-op/PvP, tolerancja pingu), `design/gdd-systems.md`, `engine-architect` |
| **Handoff OUT** | ADR architektury sieciowej, protokół pakietów (`delta snapshots`), pętla *prediction/reconciliation*, hash-check *desyncu* |
| **Bramka / DoD** | Bramka **G1–G4**: jawny wybór modelu w ADR, 0 ufania klientowi w krytycznych wartościach, deterministyczny *tick* / brak *desyncu* |
| **Nie robi** | Nie wdraża orkiestracji serwerów (`backend-matchmaking-and-servers`), anti-cheatu/moderacji (`anti-cheat-and-net-security`) ani testów chaosu (`network-qa-and-soak-tester`) |

## 1. Wybór architektury sieciowej (przed kodowaniem!)
| Model | Kiedy wybrać | Ryzyko główne |
|---|---|---|
| **P2P + Relay** (Steamworks Relay / NAT traversal) | Co-op 2–4 znajomych bez konkurencyjnego PvP | Host advantage, oszustwa po stronie hosta |
| **Dedicated Authoritative Server** | PvP, rankingi, ekonomia współdzielona, > 4 graczy | Koszt infrastruktury, *cold start*, DDoS |
| **Rollback Netcode** (deterministyczna symulacja!) | Bijatyki, szybkie akcje 1v1 / arena | Wymaga 100% determinizmu (`fixed-timestep`, brak losowego `float`!) |
| **Lockstep / Deterministic State Sync** | Strategie RTS / turowe | Najmniejszy ruch sieciowy, ale każdy *desync* psuje mecz |

## 2. Twarde reguły
1. **Responsywność pomimo pingu:** Rozdziel symulację od renderowania: *client-side prediction*, *server reconciliation*, *entity interpolation* (`~100 ms` bufora) i *lag compensation* z twardym limitem cofnięcia (`<= 200 ms`).
2. **Kontrola *desyncu*:** W *rollback/lockstep* używaj `ReplayTape` i okresowego hash-checku stanu co `N` ticków — przy rozjeździe zapisuj `tick`, `seed` i oba hashe do lokalnego odtworzenia.
3. **Oszczędny protokół:** Wysyłaj *delta snapshots* i kwantyzowane pozycje/kąty; określ budżet `bytes/s/client` i `tick-time p99` na stałym `fixed-timestep`.
4. **Nigdy nie mieszaj logiki z I/O sieci:** Symulacja pozostaje czystą funkcją (`tick(state, inputs)`), żeby dało się ją odpalać lokalnie, na serwerze i w testach headless.

## Check-lista odbioru (DoD)
- [ ] Wybór modelu (`P2P+Relay` / `Authoritative` / `Rollback` / `Lockstep`) zapisany w ADR z uzasadnieniem kosztów i pingu.
- [ ] Zdefiniowany `fixed-timestep`, budżet `bytes/s/client` i limit *lag compensation* (`<= 200 ms`).
- [ ] Hash-check stanu symulacji wykrywa *desync* z dokładnością do `tick` i `seed`.
