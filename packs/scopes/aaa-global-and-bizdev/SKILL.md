---
name: aaa-global-and-bizdev
description: Pakiet kontekstowy poziomu AAA i globalnego wydawnictwa: certyfikacja konsol (TRC/TCR/Lotcheck, interruption & compatibility QA), LQA i kulturalizacja (DE/FR/CJK/RTL), reżyseria i pipeline VO/dubbingu, LiveOps & monetyzacja bez dark patterns, Trust & Safety / wsparcie gracza, BizDev (pitch deck, umowy wydawnicze, IP, P&L) oraz fizyka/mocap/facial rigging. Ładuj wyłącznie dla projektów globalnych/AAA (--profile aaa).
---
# Moduł AAA — Global Ship, Konsole, LQA, VO, LiveOps & BizDev

> **Pakiet opcjonalny:** ładuj wyłącznie przy skali globalnej / konsolowej / wydawniczej (`--packs scopes/aaa-global-and-bizdev` lub `--profile aaa`). Nie włączaj do małych projektów indie 2D!

## 1. Console Porting & Certification QA (`TRC` / `TCR` / `Lotcheck`)
- Zgodność z wymaganiami Sony (`TRC`), Microsoft (`TCR`/`XR`) i Nintendo (`Lotcheck`): prawidłowe nazwy przycisków/kontrolerów, obsługa braku sieci i *save corruption*, ***interruption QA*** (odłączenie pada, *sleep/resume*, przełączenie użytkownika, brak miejsca na dysku), ***compatibility QA*** (różne GPU/RAM/Proton/SteamOS) i stały FPS na *min-spec*.

## 2. Localization QA (`LQA`) & Culturalization
- Dla wydań `> 2` języków (`DE`, `FR`, `ES`, `ZH`, `JA`, `KO`, `AR`): test tłumaczeń **w żywym buildzie** — ucinanie stringów, łamanie linii, fonty `CJK` i układ `RTL`, zgodność kontekstu sceny, terminologia platform konsolowych i wrażliwość kulturowa (osobno od samego tłumaczenia `localization-manager`!).

## 3. Voice Director, VO Casting & Dialogue Pipeline
- Casting i próby ról → **pisemne umowy na prawa do głosu i jasny zakaz nieautoryzowanego trenowania AI** → sesje nagrań + *pickups* → konwencja nazewnictwa tysięcy plików (`CHAR_SCENE_LINE_TAKE`) → obróbka głośności, metadane *lip-sync* i *subtitles sync*.

## 4. LiveOps & Monetization Ops (tylko gry *live-service*)
- Kalendarz sezonów/eventów, ***feature flags* / *remote config*** (zmiana bez nowego buildu w sklepie!), segmentacja i A/B testy — **przy bezwzględnym przestrzeganiu PEGI 2026 i zakazu *dark patterns* UE/DSA** (patrz `compliance-and-rating-officer`).

## 5. Trust & Safety, Moderation & Player Support
- Kolejka zgłoszeń graczy, eskalacja naruszeń, filtry toksyczności, procedury ochrony nieletnich i *SLA* wsparcia klienta (wymagane dla gier społecznościowych/UGC).

## 6. BizDev, Publishing, Finance & Legal / IP
- Pitch deck + grywalny *Vertical Slice*, budżet i *P&L / runway*, **audyt umów wydawniczych przed podpisem** (*recoupment*, *revenue share*, kto posiada **IP** i prawa do sequela — lekcja postmortem *Rise of Industry*!), znaki towarowe i zarządzanie podwykonawcami (*outsourcing manager*). *Zawsze weryfikuj z prawnikiem!*

## 7. Physics, Destruction, Mocap & Facial Rigging
- Dedykowana fizyka/ragdoll/destrukcja (budżet CPU i determinizm), czyszczenie nagrań *motion capture*, fotogrametria oraz *facial blendshapes* dla zbliżeń kinowych.

## Check-lista odbioru (DoD)
- [ ] Przejście listy *interruption*, *compatibility* i platformowych wymogów certyfikacyjnych przed wysyłką.
- [ ] Każde wydanie `> 2` języków przeszło *LQA* w żywym buildzie (fonty, ucięcia, kulturalizacja).
- [ ] Jeśli jest VO: pisemne zgody/licencje na głos każdego aktora; jeśli jest *live-service*: kalendarz + compliance PEGI/UE.
- [ ] Przed podpisaniem umowy wydawniczej sprawdzono *recoupment*, *rev-share* i własność IP z prawnikiem.
