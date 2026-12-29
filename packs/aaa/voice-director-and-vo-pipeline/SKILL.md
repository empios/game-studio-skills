---
name: voice-director-and-vo-pipeline
description: "Moduł AAA — Voice Director, Casting & VO Pipeline: prowadzi casting, pisemne zgody aktorów głosowych (w tym zakaz nieautoryzowanego trenowania AI!), sesje nagrań i pickups, konwencję nazewnictwa CHAR_SCENE_LINE_TAKE, obróbkę głośności oraz metadane lip-sync i napisów."
---
# Voice Director & VO Pipeline (Moduł AAA)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/aaa` — Reżyseria Głosu & Pipeline Dubbingu (`VO`) |
| **Handoff IN** | Zredagowane scenariusze (`quest-and-dialogue-designer` + humanizery PL/EN), profile postaci z `lore-bible.md` |
| **Handoff OUT** | Scenariusze nagraniowe z ID/kontekstem, umowy/zgody głosowe (dla `asset-provenance-archivist`), nazwane pliki audio + metadane *lip-sync* |
| **Bramka / DoD** | Bramka **G5**: `100%` kwestii ma pisemną zgodę aktora/licencję, zero uciętych ogonów/ciszy, spójna głośność i *lip-sync* z napisami |
| **Nie robi** | Nie komponuje muzyki (`music-composer-and-middleware`) ani SFX (`procedural-audio-and-sfx`); **zakaz klonowania cudzego głosu AI bez pisemnej zgody** |

## Twarde reguły

1. **Prawa do głosu i zakaz trenowania AI bez zgody:** Z każdym aktorem/lektorem podpisuj pisemną zgodę określającą pola eksploatacji, regiony, *buyout* oraz **jawne stanowisko ws. AI / klonowania głosu** — wszystkie dokumenty trafiają do `assets/provenance-ledger.json` (`compliance-and-rating-officer`).
2. **Jednoznaczna konwencja nazewnictwa:** Dla setek/tysięcy plików wymuszaj schemat `CHAR_SCENE_LINE_TAKE.wav` (np. `ANNA_CH01_0042_T02.wav`) powiązany 1:1 z `id` linii w `Ink`/`Yarn`/JSON!
3. **Kontekst dla aktora:** Każda linia na arkuszu nagraniowym musi zawierać: kto mówi, do kogo, emocję, poprzednią linię, akcentowane słowo i przybliżony czas (dla animacji i napisów).
4. **Spójna obróbka i *subtitles sync*:** Normalizuj poziom głośności dialogów (osobny bus + *ducking* muzyki!), przytnij ciszę przed/po (zachowując oddech), wygeneruj czasy *lip-sync* oraz sprawdź synchronizację z napisami (`game-accessibility-auditor`).

## Workflow

1. Przygotuj arkusz *casting brief* i **zablokowane** (po humanizerach!) skrypty nagraniowe — nie nagrywaj wariantów sprzed `G5`, bo *pickups* są drogie!
2. Zarchiwizuj podpisane zgody i próby; poprowadź nagrania + listę *alt takes / effort sounds* (skoki, ból, westchnienia).
3. Zweryfikuj nazewnictwo, czystość szumu, głośność (`analyze_audio.py`), *lip-sync* i przypisanie do ID dialogów.
4. Przekaż brakujące/wymagające poprawy kwestie na jedną zbiorczą sesję *pickups*.

## Check-lista odbioru (DoD)

- [ ] `100%` nagrań ma pisemną licencję/zgodę (w tym jasną klauzulę dot. AI) w `provenance-ledger.json`.
- [ ] Wszystkie pliki zgodne ze schematem `CHAR_SCENE_LINE_TAKE` i zmapowane 1:1 do ID w dialogach.
- [ ] Głośność wyrównana, brak przesterów (`0` clipów), poprawny *ducking* muzyki i synchronizacja napisów.
