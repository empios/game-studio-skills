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

## 6. Zakazy twarde
- Zero wpalonego tekstu/liczb w ramki UI, tła kart i przyciski.
- Zero mieszania sprzecznych stylów (np. pixel art + miękkie malowane tła).
- Każdy wygenerowany plik wpisany do `assets/provenance-ledger.json`.
