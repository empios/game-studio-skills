# Art Bible — `<TYTUŁ GRY>`

- **Wersja:** `1.0` · **Bramka:** `G3: Anchor Art Gate`

## 1. Tożsamość wizualna (3 słowa kluczowe)
- Słowo 1 / Słowo 2 / Słowo 3
- Czym ta gra NIE jest (zakazy klisz gatunkowych):

## 2. Gramatyka materiałów i światła
- Powierzchnie dominujące:
- Kierunek i temperatura światła głównego / akcentowego:
- Cień i kontrast w skali gameplayu:

## 3. Paleta (3 warstwy)
- Neutralna baza / tło (`<= 70%` ekranu):
- Drugi plan / struktury (`~20%`):
- Akcenty interaktywne / zagrożenia (`<= 10%`):

## 4. Sylwetki i czytelność
- Jak odróżnić sojusznika / wroga / loot **w czarnej sylwetce** bez koloru:
- Rozdzielczość docelowa i gęstość pikseli (np. px/m lub rozmiar kafla):

## 5. Przepływ produkcji 2-etapowej
- **Etap 1 (subskrypcja — Nano Banana):** lista zatwierdzonych *anchor frames* (`art/anchors/`).
- **Etap 2 (lokalne ComfyUI):** nazwa workflowu `workflow_api.json`, LoRA, seed range, CFG, sampler, upscale.
- **3D (Blender):** skala (`1 unit = 1 m`), oś `+Z` up, docelowe budżety trójkątów i texel density.

## 6. Reguły anty-kitbash i budżet
- **3 kierunki rozważone na start** (wybrany + 1 zdanie *za/przeciw*):
- ***One surface language*** (zużycie krawędzi, brud od gruntu, faktura; w tym stworzenia):
- ***Planned vs grown*** i ślady aktywności na ziemi (zakaz idealnych okręgów z kodu):
- **Wymiary fizyczne** (np. `drzwi = 2.0 m`, `broń = 0.2 m`) + limit gładkiej ściany (`<= ~4 m`):
- **Budżet renderu:** trójkąty / `ms` per etap (np. `1 ms/etap, max 4 ms`) + nasycenie mierzone ***as drawn*** po oświetleniu:
- **Zero wpalonego tekstu/liczb** w ramki UI, tła kart i przyciski.
- **Zero mieszania epok/stylów**; każdy plik wpisany do `assets/provenance-ledger.json`.

## 7. Kept as they are (NIE ruszać bez polecenia człowieka)
- `<ścieżka assetu>` — zatwierdzone `<data>`

## 8. Rulings (data — dosłowne słowa właściciela projektu)
- `<data>`: „`<np. mur zostaje prosty, nie proponuj krzywego drugi raz>`”
