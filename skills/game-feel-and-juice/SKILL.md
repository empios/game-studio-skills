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
3. **Oszczędny *hit-stop*:** Zatrzymanie symulacji `30–90 ms` wyłącznie dla mocnych uderzeń (krytyk, zabójstwo, wyłom) — nigdy na każdym kliknięciu karty ani zwykłym kroku; pilnuj, by input był buforowany podczas *hit-stopu*!
4. **Trauma-based camera shake:** Używaj zanikającego parametru `trauma ∈ [0, 1]` podniesionego do kwadratu (`shake = trauma²`) i ograniczaj maksymalne przesunięcie — z obowiązkowym wyłącznikiem dostępności (`game-accessibility-auditor`).
5. **Reaguj też na porażkę i odrzucenie:** Puste kliknięcie/brak amunicji daje suchy *click* audio + subtelny `80 ms` poziomy *nudge* (`3–4px`) — gracz od razu wie, że przycisk zadziałał, tylko akcja była nielegalna.

## Workflow

1. Przejdź kluczowe akcje gry (ruch, atak/karta, obrażenia otrzymane, blok/unik, zdobycie zasobu, błąd, koniec tury, wygrana/przegrana).
2. Dla każdej akcji sprawdź 3 fazy: *anticipation* (zapowiedź), *impact* (uderzenie + klatka błysku/dźwięk), *follow-through* (cząsteczki, zanik).
3. Wdróż poprawki najmniejszym kosztem (współdzielony `TweenPool`, `Camera2D.shake`, emisja `AudioEvent`/`FxEvent`).
4. Sprawdź zachowanie w `prefers-reduced-motion` oraz przy szybkich powtórzonych kliknięciach.

## Check-lista odbioru (DoD)

- [ ] Każda kluczowa akcja ma min. 2 zsynchronizowane kanały feedbacku (np. ruch + SFX).
- [ ] *Hit-stop* nie gubi buforowanego inputu ani nie psuje zegara `fixed-timestep`.
- [ ] Żaden efekt *juice* nie modyfikuje pozycji koliderów ani determinizmu reguł.
- [ ] Istnieje wyłącznik / tłumienie wstrząsów kamery pod dostępność.
