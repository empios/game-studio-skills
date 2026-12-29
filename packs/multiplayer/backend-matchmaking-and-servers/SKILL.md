---
name: backend-matchmaking-and-servers
description: "Moduł Multiplayer — Backend, Matchmaking, Lobby & Dedicated Servers: projektuje stateless lobby/matchmaking, kontenery Docker dla serwerów gry, disconnect/reconnect, migrację hosta, persistence i skalowanie kosztów infrastruktury."
---
# Backend, Matchmaking & Dedicated Servers (Moduł Multiplayer)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/multiplayer` — Backend, Lobby & Serwery Dedykowane |
| **Handoff IN** | ADR z `multiplayer-games`, szacowana liczba jednoczesnych graczy (`CCU`), wymagania CI/CD z `build-and-devops-engineer` |
| **Handoff OUT** | Kontenery `Dockerfile`/compose serwera, kontrakty API lobby/matchmaking, logika `reconnect` i migracji hosta, szacunek kosztów |
| **Bramka / DoD** | Bramka **G4–G6**: działający lokalny stack z 2 klientami, poprawny *reconnect* do trwającej sesji, brak wycieku IP graczy (relay!) |
| **Nie robi** | Nie projektuje kodu *prediction/rollback* (`multiplayer-games`) ani reguł anti-cheat/moderacji (`anti-cheat-and-net-security`) |

## Twarde reguły

1. **Oddziel *stateless* od *stateful*:** Logowanie, kolejki, *lobby* i profile trzymaj w lekkim *stateless API*; mecze trzymaj w osobnych, krótkotrwałych procesach *room server* (`Docker`).
2. **Obsługa przerw (*reconnect* & migracja hosta):** Zawsze projektuj okno powrotu do meczu (`30–120 s` *grace window*) z resynchronizacją pełnego *snapshotu*; dla `P2P` określ zachowanie po wyjściu hosta.
3. **Zero wycieku adresów IP:** Dla co-op i PvP używaj *relay* (np. Steamworks Networking Sockets / relay TURN), aby gracze nie poznawali swoich bezpośrednich adresów IP (ochrona przed DDoS/doxxingiem i RODO!).
4. **Koszt i *cold start* pod kontrolą:** Przelicz koszt `$/mies.` przy `100`, `1 000` i `10 000 CCU`, ustaw automatyczne usypianie pustych pokojów i *graceful shutdown* z zapisem wyniku.

## Workflow

1. Zaprojektuj cykl życia sesji: `queue/lobby → allocate room → join (token!) → play → reconnect → finalize → teardown`.
2. Skonteneryzuj serwer dedykowany (`Docker`) i uruchom go w CI razem z *health-checkiem* i metrykami `tick-time p99` / RAM.
3. Przekaż wersjonowane kontrakty sesji do `anti-cheat-and-net-security`, `build-and-devops-engineer` i `network-qa-and-soak-tester`.

## Check-lista odbioru (DoD)

- [ ] Pełny cykl `lobby → play → reconnect → teardown` działa w lokalnym środowisku `Docker`.
- [ ] Brak bezpośredniego ujawniania IP graczy (zastosowany *relay*); *graceful shutdown* nie gubi postępu.
- [ ] Wyliczony budżet kosztów infrastruktury dla `100 / 1k / 10k CCU`.
