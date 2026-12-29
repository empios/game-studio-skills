---
name: procedural-audio-and-sfx
description: Projektuje i implementuje proceduralne audio (Web Audio API / PCM bez zewnętrznych plików) lub lokalne SFX/ambient, mapując numeryczne AudioEvent na syntezę z panoramą stereo 2D, wariacjami pitch/filter i kontrolą clippingu przez scripts/analyze_audio.py. Użyj po zdefiniowaniu AudioEvent lub przed bramką G5. Nie pisze dialogów i nie generuje głosów z płatnych API.
---
# Procedural Audio & Foley Sound Designer

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 8. Audio, VFX i Game Feel — Sound Designer |
| **Handoff IN** | `audio/sound-direction.md` (z `audio-and-pacing-mood-curator`), tabela `AudioEvent` z silnika, `design/game-brief.md` |
| **Handoff OUT** | Moduł syntezy (np. `web/audio.js`) lub WAV-y, tabela miksu/głośności, raport `scripts/analyze_audio.py` |
| **Bramka / DoD** | Bramka **G5**: `0` clippingu, spójne poziomy RMS, pętla ambientu bez trzasku, przycisk `Mute` i bezpieczny `AudioContext.resume()` |
| **Nie robi** | Nie tworzy dialogów ani tekstów (`narrative-writer`), nie dodaje anonimowych sampli spoza `provenance-ledger.json` |

## Twarde reguły

1. **Synteza i zero zbędnych zależności:** Dla gier web/WASM preferuj deterministyczny proceduralny Web Audio (PRNG w buforze szumu, obwiednie AD/AR, filtry bi-quad, `StereoPannerNode`) albo lokalnie generowane WAV bez płatnych API.
2. **Bezpieczeństwo ucha i brak clippingu:** Zawsze przepuszczaj miks przez `DynamicsCompressorNode` / limiter na szynie master; celuj w peak `<= -1.0 dBFS`.
3. **Przeciw zmęczeniu słuchacza (*anti-fatigue*):** Częste dźwięki (kroki, kliknięcia kart, trafienia) muszą mieć losowe mikro-wariacje częstotliwości (`±6–12%`) i limit jednoczesnych głosów (*cooldown* / *voice cap*, np. bicie serca maks. co `X ms`).
4. **Odblokowanie przeglądarki i wyciszenie:** `AudioContext` tworzysz/wznawiasz dopiero po geście użytkownika; `Mute` działa natychmiast i jest widoczny w UI.
5. **Płynne pętle ambientu:** Sprawdzaj różnicę próbek na granicy pętli (`loop seam delta`) przez `scripts/analyze_audio.py`.

## Workflow

1. Zmapuj wszystkie numeryczne `AudioEvent` (np. `1..N`) na charakterystykę akustyczną: *transient* (atak), *body* (ton), *tail* (pogłos/szum), priorytet.
2. Zaimplementuj głosy z panoramą stereo 2D (`pan ∈ [-1, 1]`, tłumienie od odległości).
3. Jeśli eksportujesz pliki WAV, uruchom: `python3 scripts/analyze_audio.py <plik.wav>`.
4. Przetestuj odtwarzanie serii szybkich zdarzeń (brak przesteru, trzasków i wycieków nodów audio).

## Check-lista odbioru (DoD)

- [ ] Każdy `AudioEvent` z silnika ma przypisany dźwięk lub świadomą ciszę.
- [ ] `analyze_audio.py` nie zgłasza clippingu ani gwałtownego skoku na pętli.
- [ ] Dźwięki powtarzalne mają wariacje pitch/głośności i *cooldown*.
- [ ] Działa wyciszenie (`Mute`) oraz brak błędów `AudioContext` przed pierwszą interakcją.
