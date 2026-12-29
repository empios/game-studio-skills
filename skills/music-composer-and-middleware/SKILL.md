---
name: music-composer-and-middleware
description: Projektuje i integruje muzykę gry oraz system muzyki adaptacyjnej (warstwy/stems, pętle, crossfade, RTPC, przejścia eksploracja-walka-boss) w middleware Wwise/FMOD, silniku audio lub przez lokalne modele Apache 2.0/MIT (np. ACE-Step) przy ścisłym audycie praw autorskich. Użyj po audio/sound-direction.md (G1) i przed bramką G5. Nie generuje pojedynczych SFX/foley (procedural-audio-and-sfx) i nie używa darmowych planów Suno/AIVA bez praw komercyjnych.
---
# Music Composer & Adaptive Audio / Middleware

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 8. Audio, VFX, Muzyka i Game Feel — Composer & Adaptive Audio Specialist |
| **Handoff IN** | `audio/sound-direction.md` (`audio-and-pacing-mood-curator`), stany/fazy z `gdd-systems.md`, lista `AudioEvent` |
| **Handoff OUT** | `audio/music-map.md` (motywy, BPM, tonacje, warstwy, przejścia), pliki/banki (`OGG`/`WAV`/banki `FMOD`/`Wwise`), metadane licencji dla `asset-provenance-archivist` |
| **Bramka / DoD** | Bramka **G5**: czyste pętle bez kliknięć na szwie, płynne przejścia między stanami, `100%` praw komercyjnych, spójna głośność (bez przesterów) |
| **Nie robi** | Nie tworzy efektów foley/UI SFX (`procedural-audio-and-sfx`), nie decyduje o klimacie od zera (`audio-and-pacing-mood-curator`), **nie używa Suno/AIVA free tier** |

## Twarde reguły

1. **Kompozycja warstwowa (*stems*), nie jeden nudny loop:** Rozpisuj kluczowe utwory na warstwy (`ambient_pad`, `pulse`, `melody`, `combat_perc`) o wspólnym BPM i długości taktu, żeby przełączać napięcie bez cięcia utworu.
2. **Bezszwowe pętle i miejsce na ciszę:** Renderuj ogon pogłosu (*reverb tail*) zawinięty na początek pętli — zero kliknięć na granicy! Pamiętaj, że cisza buduje napięcie lepiej niż ciągła ściana dźwięku.
3. **RTPC i przejścia muzyczne:** Mapuj zmienne gry (np. `hp_ratio`, `threat_level`, `boss_phase`) na głośność warstw, filtr dolnoprzepustowy lub zmianę sekcji w `FMOD`/`Wwise` albo Web Audio/Godot `AudioStreamSynchronized`.
4. **Czerwona linia licencyjna:** Jeśli używasz AI do szkicu/generacji muzyki, stosuj wyłącznie narzędzia z jawnymi prawami komercyjnymi (np. lokalne **`ACE-Step`**, Apache 2.0/MIT) i wpisz je do `provenance-ledger.json` pod Steam AI Disclosure. **Zakaz darmowych planów Suno i AIVA** (brak praw komercyjnych / własność dostawcy!).
5. **Budżet wagi i głośności:** Dla web/WASM kompresuj długie pętle do lean `OGG`/`MP3`/`AAC` (streaming); utrzymuj zapas dynamiki pod SFX (`procedural-audio-and-sfx`) i wyrównanie trailera do `-14 LUFS`.

## Workflow

1. Odbierz `audio/sound-direction.md` i stwórz `audio/music-map.md` (motyw przewodni, biomy/sceny, BPM, tonacje, punkty *transition*).
2. Przygotuj warstwy muzyczne (autorskie, licencjonowane komercyjnie lub lokalne `ACE-Step`) z równymi taktami i zawiniętym *tail*.
3. Przepuść eksporty przez `skills/procedural-audio-and-sfx/scripts/analyze_audio.py` (0 clippingu, poprawne szczyty).
4. Zintegruj triggery/RTPC (`Wwise` / `FMOD` / Web Audio / silnik) i przetestuj płynność przejść w trakcie rozgrywki.
5. Przekaż pełny rejestr pochodzenia utworów i licencji (w tym ewentualne zgłoszenie AI) do `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] `audio/music-map.md` opisuje wszystkie stany gry, BPM, tonacje i przejścia bezszwowe.
- [ ] Brak kliknięć na pętlach i `0` próbek obciętych (*clipping*).
- [ ] Muzyka zostawia pasmo dla SFX i dialogów (ducking lub osobny bus głośności w menu!).
- [ ] `100%` utworów ma zweryfikowaną licencję komercyjną w `provenance-ledger.json` (zero Suno/AIVA free tier).
