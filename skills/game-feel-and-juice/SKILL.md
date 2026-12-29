---
name: game-feel-and-juice
description: Audytuje (tryb scan) i wzmacnia odczucie gry (tryb apply): hit-stop, trauma-based screen shake, squash & stretch, anticipation/follow-through, feedback odrzuconej akcji i spójny timing audio-wizualny bez modyfikacji hitboxów. Użyj po bramce G4 na działającym Vertical Slice. Nie zmienia liczb balansu ani core loopu.
---
# Game Feel & Juice Specialist

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 8. Audio, VFX i Game Feel — Game Feel Specialist |
| **Handoff IN** | Działający build z bramki **G4** (Vertical Slice) |
| **Handoff OUT** | Raport `qa/juice-audit.md` (*scan*) + konkretne poprawki timingu/feedbacku (*apply*) |
| **Bramka / DoD** | Każda kluczowa akcja (trafienie, blok, karta, odrzucenie, śmierć) ma natychmiastową odpowiedź audio-wizualną bez psucia kolizji |
| **Nie robi** | Nie zmienia obrażeń/kosztów (`economy-balancer`), nie zmienia logiki kolizji ani zasad gry |

## Twarde reguły

1. **Najpierw `scan`, potem `apply`:** Zawsze wypisz tabelę 5–10 kluczowych akcji gracza i brakujące kanały odpowiedzi (`wizualny`, `ruch kamery/obiektu`, `dźwiękowy`, `UI`), zanim ruszysz kod.
2. **Efekty wizualne NIE ruszają hitboxów:** *Squash & stretch*, odrzut kosmetyczny i *trauma shake* działają wyłącznie na warstwie renderu/kamery — symulacja kolizji pozostaje nietknięta.
3. **Skalibrowany *hit-stop* (`40–160 ms`) i test izolacji:** Dobieraj *hit-stop* do ciężaru ciosu (`~50 ms` lekki, do `~150 ms` ciężki) — pilnuj, by w combo nie zamrażać gry na `> 1 s`! Każdy efekt *juice* trzymaj za osobnym parametrem (*gdy nie wiesz, co działa: wyłącz wszystkie i dodawaj po jednym*). Buforuj input podczas *hit-stopu*.
4. **Mechaniki wybaczające (*forgiveness*) i *trauma shake*:** W grach akcji/platformowych wdróż (z `save-input-and-perf-engineer`): ***coyote time* (`80–150 ms`, start `100 ms`), *input buffer* (`100–120 ms`), *variable jump height / early fall*, *anti-gravity apex*, *corner clip***. Dla kamery używaj `shake = trauma²` z limitem i przełącznikiem dostępności (`game-accessibility-auditor`).
5. **Reaguj też na porażkę i odrzucenie:** Puste kliknięcie/brak amunicji daje suchy *click* audio + subtelny `80 ms` poziomy *nudge* (`3–4px`) — gracz od razu wie, że przycisk zadziałał, tylko akcja była nielegalna.

## Workflow

1. Przejdź kluczowe akcje gry (ruch, skok, atak/karta, obrażenia otrzymane, blok/unik, zdobycie zasobu, błąd, koniec tury, wygrana/przegrana).
2. Dla każdej akcji sprawdź 3 fazy: *anticipation* (zapowiedź), *impact* (uderzenie + błysk/dźwięk), *follow-through* (cząsteczki, zanik) oraz parametry *forgiveness*.
3. Wdróż poprawki najmniejszym kosztem (współdzielony `TweenPool`, `Camera2D.shake`, emisja `AudioEvent`/`FxEvent`), izolując każdą wartość pod strojenie.
4. Sprawdź zachowanie w `prefers-reduced-motion` oraz przy szybkich powtórzonych kliknięciach/combo.

## Check-lista odbioru (DoD)

- [ ] Każda kluczowa akcja ma min. 2 zsynchronizowane kanały feedbacku (np. ruch + SFX).
- [ ] *Hit-stop* (`40–160 ms`) nie gubi buforowanego inputu ani nie zamraża combo; `fixed-timestep` nietknięty.
- [ ] Jeśli gra zręcznościowa/platformowa: dostrojone *coyote time* + *input buffer* (+ skokowe *forgiveness*).
- [ ] Żaden efekt *juice* nie modyfikuje koliderów; istnieje wyłącznik shake’u i błysku.
