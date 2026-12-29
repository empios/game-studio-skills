---
name: concept-gen-subscription
description: Realizuje Etap 1 hybrydowego pipeline'u graficznego w narzędziach subskrypcyjnych (np. Google Nano Banana / Pro / 2 / 3): moodboardy, key art, turnaroundy postaci i zatwierdzoną klatkę wzorcową (anchor frame). Użyj przed bramką G3, żeby szybko zablokować styl i spójność referencyjną. Nie wykonuje masowej produkcji wariantów, tekstur tileable ani inpaintingu batchowego (to rola comfyui-local-pipeline).
---
# Concept Artist — Etap 1: Subskrypcja (np. Nano Banana)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 5. Kierownictwo Artystyczne — Concept Artist (Chmura / Subskrypcja) |
| **Handoff IN** | `art/art-bible.md`, lista potrzebnych rodzin assetów / brief postaci |
| **Handoff OUT** | `art/anchors/*.png` (1 zatwierdzony *anchor frame* na rodzinę), `art/prompts/*.md`, wpis dla `asset-provenance-archivist` |
| **Bramka / DoD** | Bramka **G3**: wysoka spójność stylu, czyste tło pod wycinanie, zapisany prompt i model |
| **Nie robi** | Nie robi masowych batchy i tekstur produkcyjnych (`comfyui-local-pipeline`), nie tnie sprite'ów (`sprite-and-atlas-engineer`) |

## Twarde reguły

1. **Tylko eksploracja i kotwice (*anchor frames*):** Subskrypcję (np. **Nano Banana / Nano Banana Pro / Nano Banana 2 / Nano Banana 3**) oszczędzaj na *moodboardy*, *key art*, *character sheets* i **1 wzorcową klatkę** na postać/lokację — masowe warianty przejmuje `comfyui-local-pipeline`.
2. **Spójność wieloreferencyjna:** Wykorzystuj obrazy referencyjne (nowsze modele Nano Banana obsługują do 14 referencji) zamiast opisywać postać od zera w każdym prompcie.
3. **Czyste tła pod ComfyUI i wycinanie:** Postacie, przedmioty i karty bez wpalonego tekstu zamawiaj na jednolitym neutralnym lub magentowym/zielonym tle (*flat solid chroma background, no shadows on backdrop*).
4. **Precyzyjne edycje zamiast losowania od nowa:** Poprawki detali wykonuj edycją regionu w tym samym wątku, żeby nie stracić tożsamości postaci i światła.
5. **Pełny ślad pod AI Disclosure:** Zawsze zapisuj dokładną nazwę modelu (np. `Nano Banana 3`), datę, prompt i liczbę referencji — uwzględnij obecność znaków wodnych **SynthID / C2PA** i zgłoś plik do `asset-provenance-archivist`.

## Workflow

1. Przeczytaj `art/art-bible.md` i przygotuj szablon promptu: `[TEMAT + SYLWETKA] + [MATERIAŁY] + [OŚWIETLENIE] + [KAMERA/PERSPEKTYWA] + [PALETA] + [TŁO POD WYCIĘCIE] + [ZAKAZY: no text, no UI frame, no watermark]`.
2. Wygeneruj 3–4 eksploracje kierunku dla każdego głównego obiektu w subskrypcji.
3. Dla zwycięskiego konceptu wygeneruj *turnaround* (przód / bok / 3/4) lub pełny arkusz pozycji do przekazania jako wejście do `comfyui-local-pipeline` (albo jako referencja do `blender-3d-mockup`).
4. Zapisz zatwierdzone obrazy w `art/anchors/` oraz pełne prompty w `art/prompts/<nazwa>.md`.
5. Przekaż listę plików do `art-director` (bramka **G3**) i `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] Każdy asset z `art/anchors/` ma zapisany plik promptu i dokładną nazwę modelu/wersji.
- [ ] Brak wpalonego tekstu, ramek UI ani artefaktów dłoni/oczu/broni.
- [ ] Tło umożliwia łatwy chroma-peel lub dalszy inpaint w lokalnym ComfyUI.
- [ ] Zgłoszono pliki do `asset-provenance-archivist` (kategoria `pre-generated` pod Steam).
