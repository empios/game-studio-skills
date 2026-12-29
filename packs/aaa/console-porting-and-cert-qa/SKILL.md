---
name: console-porting-and-cert-qa
description: "Moduł AAA — Console Porting & Certification QA (TRC/TCR/Lotcheck): sprawdza wymogi Sony/Microsoft/Nintendo, prawidłowe glify przycisków, interruption QA (odłączenie pada, sleep/resume, brak miejsca), compatibility QA (różne GPU/RAM/Proton/SteamOS) i stały FPS na min-spec."
---
# Console Porting & Certification QA (Moduł AAA)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/aaa` — Portowanie Konsolowe & Certyfikacja (`TRC`/`TCR`/`Lotcheck`) |
| **Handoff IN** | Build release candidate z `build-and-devops-engineer`, macierz platform z `game-brief.md`, raport wydajności `save-input-and-perf-engineer` |
| **Handoff OUT** | Lista kontrolna `TRC`/`TCR`/`Lotcheck`, raport *interruption QA* i *compatibility QA*, lista blokerów certyfikacji |
| **Bramka / DoD** | Bramka **G6 (konsole / global ship)**: `0` blokerów certyfikacji, poprawna obsługa braku sieci, przerw i uszkodzonego zapisu |
| **Nie robi** | Nie zastępuje oficjalnego pre-certyfikatu prawnego ani testów reguł (`qa-formal-and-soak-tester`) |

## Twarde reguły

1. **Zawsze aktualne specyfikacje platformowe:** Przed wysyłką przejdź pełne aktualne listy Sony (`TRC`), Microsoft (`TCR`/`XR`), Nintendo (`Lotcheck`) oraz Steam Deck Verified (`dynamic glyphs`, `1280×800`, brak małych fontów!).
2. ***Interruption QA* jest obowiązkowe:** Sprawdź odłączenie kontrolera w środku walki, *sleep/resume*, przełączenie profilu użytkownika, brak połączenia z siecią, brak miejsca na dysku i wyłączenie konsoli w trakcie zapisu (*atomic save*!).
3. **Nazwy i ikony platformowe:** Nigdy nie pokazuj przycisków Xbox na PlayStation ani klawiatury na Switchu; przestrzegaj oficjalnej terminologii sieci/sklepów danej platformy.
4. ***Compatibility QA* & *min-spec*:** Przetestuj minimalną specyfikację GPU/RAM/CPU, różne proporcje ekranu (`16:9`, `16:10`, `21:9`), Linux/SteamOS/Proton i brak twardych *soft-locków* przy niskim FPS.

## Workflow

1. Przygotuj macierz platform i listę ryzyk certyfikacyjnych jeszcze przed G4 (żeby nie przepisywać systemu zapisów tuż przed premierą!).
2. Wykonaj testy *interruption*, *storage/corrupted save*, *offline mode* i *dynamic controller switching*.
3. Zgłoś każdy bloker certyfikacji jako `P0` z krokami reprodukcji (`templates/bug-report.md`) do `build-and-devops-engineer` i `save-input-and-perf-engineer`.
4. Wydaj rekomendację `GO / NO-GO` pod zgłoszenie certyfikacyjne.

## Check-lista odbioru (DoD)

- [ ] Przejście testów *interruption QA* (pad, *sleep/resume*, zmiana konta, brak sieci, brak miejsca na dysku).
- [ ] Poprawne glify/nazwy przycisków na każdej platformie i odporność na uszkodzony plik zapisu.
- [ ] Zaliczony test *compatibility QA* (w tym *min-spec* i SteamOS/Proton).
