---
name: game-accessibility-auditor
description: Audytuje gry i UI pod kątem dostępności (Xbox Accessibility Guidelines, Game Accessibility Guidelines, EAA): kontrast >= 4.5:1 (scripts/check_contrast.py), niezależność od samego koloru, limit błysków <= 3 Hz, pełna obsługa klawiatury/pada, skalowanie fontów i czytelność na Steam Decku 1280x800. Użyj przy makietach G2 i przed bramką G6. Nie przeprojektowuje całej estetyki gry.
---
# Game Accessibility Auditor (XAG / GAG / EAA)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 6. UI, UX i Dostępność — Accessibility Specialist |
| **Handoff IN** | Paleta, makiety `ui-wireframe-mockup` lub działający build (`1280×720` i `1280×800`) |
| **Handoff OUT** | Raport z `scripts/check_contrast.py`, lista naruszeń (`plik:linia`) i priorytety poprawek |
| **Bramka / DoD** | Bramka **G6**: kontrast tekstu `>= 4.5:1`, UI `>= 3.0:1`, brak informacji *tylko kolorem*, `<= 3 Hz` błysków |
| **Nie robi** | Nie zastępuje `game-ui-designer` ani `anti-ai-slop-design` w redesignie całej gry |

## Twarde reguły

1. **Kontrast mierzony, nie „na oko”:** Każdą parę kolorów (tekst/tło, przycisk, stan disabled, badge) sprawdzaj przez `scripts/check_contrast.py`. Tekst `>= 4.5:1`, duży tekst/elementy UI `>= 3.0:1`.
2. **Nigdy sam kolor:** Stan zagrożenia, rzadkość karty, frakcja lub zatrucie muszą mieć **dodatkową cechę** — ikonę, kształt, etykietę albo wzór (zaburzenia widzenia barw dotyczą ok. `1/12` mężczyzn i `1/200` kobiet — sprawdzaj deuteranopię, protanopię i tritanopię!).
3. **Bezpieczeństwo fotosensytywności:** Zero błysków pełnoekranowych `> 3 Hz`; respektuj `prefers-reduced-motion` (i przełącznik w menu gry wyłączający screen shake / scanlines / mocne migotanie).
4. **Nawigacja bez myszy i dynamiczne glify:** Cała pętla menu i rozgrywki osiągalna klawiaturą/padem (`Tab`, strzałki, `Enter`/`Space`, `Esc`) z widocznym `:focus-visible`. Jeśli gra wspiera klawiaturę i pada, **ikony sterowania przełączają się automatycznie** przy zmianie urządzenia.
5. **Czytelność Steam Deck (`1280×800`):** Minimalny rozmiar czytelnego tekstu UI odpowiada min. ~`12–14px` w skali docelowej (na ekranie 7" nie może zamienić się w nieczytelny pył).
6. **European Accessibility Act (`EAA`, Dyrektywa `(UE) 2019/882`, od `28.06.2025`):** Nowe serwisy internetowe, sklepy e-commerce, koszyk/płatności, aplikacje mobilne i usługi online kierowane do konsumentów w UE muszą spełniać wymogi dostępności od startu (starsze usługi mają okres przejściowy do `28.06.2030`). Dla gier *via WWW* i sklepów bezpośrednich audytuj **cały *web chrome* (logowanie, nawigację, checkout, ustawienia, czytnik ekranu/ARIA)** i oznacz sporny zakres samej rozgrywki do weryfikacji z `compliance-and-rating-officer`.

## Workflow

1. Wyeksportuj aktywne pary kolorów z CSS/motywu do pliku JSON i uruchom `python3 scripts/check_contrast.py <palette.json>`.
2. Sprawdź grę bez dźwięku (czy wszystkie komunikaty krytyczne mają sygnał wizualny/napisy?) i bez myszy (tab-order, `Esc`).
3. Zweryfikuj brak przekroczeń `3 Hz` w efektach obrażeń/alarmów (`vfx-and-shader-artist`).
4. Zapisz raport `qa/accessibility-report.md` z oznaczeniem `BLOCKER / MAJOR / MINOR`.

## Check-lista odbioru (DoD)

- [ ] `check_contrast.py` zwraca `PASS` dla wszystkich głównych par tekst/tło i elementów UI.
- [ ] Żadna kluczowa informacja nie zależy wyłącznie od koloru.
- [ ] Istnieje opcja ograniczenia ruchu/shake'u i zero błysków `> 3 Hz`.
- [ ] Menu i gra obsługują nawigację klawiaturą z wyraźnym fokusem.
