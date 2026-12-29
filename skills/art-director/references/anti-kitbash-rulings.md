# Anty-Kitbash, Spójność Wizualna i Dziennik Decyzji (`r/aigamedev`, 2026)

Zasady syntetyzowane z praktycznych postmortemów (`u/Sirramza` Part 2, *Soul Pawn*, `u/CrispyOwl717`, `u/HearthlightDev`) chroniące grę przed efektem „sklejki losowych assetów AI” (*kitbash*).

## 1. Jak rozpoznać i zablokować *kitbash*

Najczęstszy błąd AI: każda świeża sesja generuje czystszą, jaśniejszą i bardziej generyczną wersję obiektu, ocenianą osobno w południe na białej kartce. Przeciwdziałanie:

1. **Najpierw 3 kierunki artystyczne:** smak łatwiej wyrazić jako *„ten, nie tamte”*. Dla każdego kierunku zapisz 1 zdanie *za* i 1 *przeciw*.
2. **Wizualna reguła fabularna (*„czyje to jest?”*):** np. upadłe imperium = idealnie cięty, symetryczny kamień; klany = krzywe drewno, skóra, liny.
3. **Zakaz obiektów z innej epoki/gatunku:** prowadź jawną mapę zamienników (np. `mur zamkowy` → `ściana przeciwwybuchowa`, `wieża` → `stalowy maszt z reflektorem`).
4. **Jeden język powierzchni (*one surface language*):** wszędzie wytarte krawędzie + brud narastający od gruntu + faktura materiału (pory, linie paneli, splot). Żadnej płaskiej plamy większej od skrzyni. Stworzenia dziedziczą ten sam reżim (ciemniejszy brzuch, kurz na nogach).
5. **Trzy skale detalu:** duża bryła, części składowe, drobne *dressing*. Brak gładkiej ściany `> ~4 m`. Nie doklejaj losowych sześcianów (*„smallpox geometry”*) — drobiazgi kadłuba maluj w teksturze.
6. **Związane luźne końce (*tied loose ends*):** każda lina, kabel i pas musi kończyć się na obiekcie, który trzyma.
7. **Paleta na strefę + JEDEN wspólny *color grade*:** podniesione cienie, lekko przygaszone nasycenie; barwy frakcji zawsze sprane, nigdy czyste. W briefie podaj fizyczne wymiary (`drzwi = 2 m`, `pistolet = 20 cm`).
8. **Planowane vs wyrosłe (*planned vs grown*):** siatki i linie proste = projekt inżynieryjny; obozy/natura = krzywe kąty, **zakaz idealnych okręgów, pierścieni i lustrzanych rozbłysków**. Ziemia pokazuje ślady ludzi (koleiny, przetarcia, ścieżki, przyciemnienie wokół ognisk).
9. **Testy liczbowe zamiast życzeń:** mierz **nasycenie już po oświetleniu w silniku (*as drawn*)**, nie w pliku źródłowym RGB (np. `skills/playtest-visual-reviewer/scripts/check_saturation_as_drawn.py`) — materiały potrafią wyjść na ekranie z `2×` nasyceniem i przepalone do bieli.
10. **Jeden prop/moduł naraz (*one prop at a time*)** i **porównanie do zatwierdzonego konceptu** (nie do tego, co „wygląda fajnie” w bieżącej iteracji).

## 2. Audyt na jednakowych ujęciach (Contact Sheet z ID)

- Fotografuj każdy asset **identycznie** (ten sam kąt, południe, najwyższe ustawienia, **na prawdziwym gruncie w silniku**, nigdy na białej kartce) z widocznym ID.
- Oznaczaj: `fits` / `borderline` / `misfit`.
- **Sortuj poprawki po częstotliwości występowania na ekranie** (*bruk wygrywa ze statuą!*) i łącz wspólne poprawki (1 materiał skóry naprawia 30 zwierząt).
- Wprowadzaj większe zmiany przez trójkolumnowy diff **`Today | Halfway | Full`** za przełącznikiem, podając liczbę trójkątów i koszt klatki (budżet `ms`, np. `1 ms/etap, max 4 ms`; najniższe ustawienie = dokładny stary wygląd).

## 3. Szablon sekcji `Kept as they are` & `Rulings` (w `art/art-bible.md`)

Chroni przed nadgorliwym agentem „ulepszającym” zatwierdzone assety i ponownym proponowaniem odrzuconych pomysłów:

```md
## Kept as they are (NIE ruszać bez polecenia człowieka)
- `assets/walls/fort_gate.glb` — zatwierdzone 2026-12-29

## Rulings (data — dosłowne słowa właściciela projektu)
- 2026-12-29: „Mur zamkowy zostaje prosty, nie proponuj krzywego drugi raz.”
```
