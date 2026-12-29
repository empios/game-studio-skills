---
name: sprite-and-atlas-engineer
description: Przetwarza surowe arkusze 2D z ComfyUI lub ręczne w gotowe zasoby silnikowe: cięcie siatki, usuwanie tła chroma-key (magenta/green peel), wyrównanie pivotów/stóp, generowanie contact sheet i pakowanie atlasów WebP+JSON. Użyj po comfyui-local-pipeline dla postaci, ikon i kafelków 2D. Nie generuje konceptów i nie projektuje ramek 9-slice UI (game-ui-designer).
---
# 2D Sprite & Atlas Technical Artist

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 3. Dział 2D — 2D Sprite & Atlas Tech Artist |
| **Handoff IN** | Surowe paski/arkusze PNG z `comfyui-local-pipeline`, `character-and-animation-2d-artist` lub `concept-gen-subscription` |
| **Handoff OUT** | Klatki PNG z kanałem alfa, `atlas.png`/`atlas.webp`, `atlas.json` (wymiary/pivoty/indeksy), `contact_sheet.png` |
| **Bramka / DoD** | Brak kolorowej obwódki chroma-key, brak skoków stóp między klatkami, waga WebP w budżecie |
| **Nie robi** | Nie generuje grafik (`concept-gen-subscription` / `comfyui-local-pipeline`), nie robi 9-slice UI (`game-ui-designer`) |

## Twarde reguły

1. **Nigdy nie zmieniaj surowych źródeł:** Trzymaj oryginały w `art/raw/`, zapisuj wyniki do `assets/sprites/` lub `web/assets/`.
2. **Automatyczne cięcie i chroma-peel:** Używaj `scripts/sprite_tools.py` (Pillow) zamiast ręcznego wycinania na oko — zachowasz powtarzalność przy regeneracji klatki.
3. **Wyrównanie *baseline* / pivotów:** Wszystkie klatki jednej postaci muszą mieć ten sam rozmiar komórki i spójny punkt zaczepienia stóp (np. `pivot=(0.5, 1.0)`), inaczej animacja „drży”.
4. **Inspekcja *contact sheet* obowiązkowa:** Zawsze obejrzyj `contact_sheet.png` (powiększony podgląd na ciemnym i jasnym tle szachownicy), żeby wyłapać fioletową/zieloną obwódkę (*halo*) lub ucięte kończyny.
5. **Konwersja końcowa do WebP z budżetem:** Dla web/WASM zapisuj lean WebP (`quality=84–90`), a dla pixel artu bezstratny PNG/WebP z filtrowaniem `nearest`.

## Workflow

1. Sprawdź siatkę (`cols × rows`) oraz kolor tła chroma-key (`magenta` lub `green`).
2. Uruchom:
   ```sh
   python3 scripts/sprite_tools.py slice-and-peel <sheet.png> \
     --cols 4 --rows 1 --key magenta --out <out_dir>
   ```
3. Wygenerowany `contact_sheet.png` obejrzyj wizualnie — zweryfikuj obrys, kontrast, ciągłość pozy i brak wycieków tła.
4. Jeśli widać *spill* na krawędziach, zwiększ `--tolerance` / `--despill` i wygeneruj ponownie.
5. Przekaż `atlas.json` + pliki WebP do `gameplay-engineer` / `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] Wszystkie klatki mają identyczne wymiary i poprawny kanał alfa (zero *halo*).
- [ ] Plik `atlas.json` pasuje do liczby klatek i nazw klipów w silniku.
- [ ] Obejrzano `contact_sheet.png` na ciemnym tle kontrolnym.
- [ ] Waga końcowa WebP/PNG mieści się w budżecie `art-bible.md`.
