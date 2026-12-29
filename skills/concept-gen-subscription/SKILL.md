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

1. **Tylko eksploracja i kotwice (*anchor frames*):** Subskrypcję (np. **Nano Banana / Pro / 2 / 3**) oszczędzaj na *moodboardy*, *key art*, *character sheets* i **1 wzorcową klatkę** na postać/lokację — masowe warianty przejmuje `comfyui-local-pipeline`. Wykorzystuj **Nano Banana 3** do czystych przezroczystych teł (nie rozjeżdża stylu jak niektóre generatory proszone o alpha BG).
2. **Spójność wieloreferencyjna i porównanie z kotwicą:** Używaj obrazów referencyjnych (nowsze Nano Banana: do 14 referencji) zamiast opisywać postać od zera. Każdą iterację porównuj do **zatwierdzonego konceptu** (nie do tego, co „wygląda fajnie”) — usuwaj niezatwierdzone dodatki!
3. **Neutralny balans bieli (zero *„piss filter”*):** Dla wielorazowych sprite’ów 2D wymuszaj **neutralny balans bieli** i równomierne miękkie światło bez wpiekanego żółto-bursztynowego zafarbu — scenę oświetli dopiero renderer z normal mapą.
4. **Czyste tła i arkusze pod kątem prostym:** Gdy potrzebny chroma-key, zamawiaj płaskie tło bez cieni (*flat solid chroma background, no shadows*). Dla animacji generuj **przód + dokładny bok `90°`** (ujęcia `3/4` deformują długość kończyn!).
5. **Pełny ślad pod AI Disclosure:** Zapisuj dokładną nazwę modelu (np. `Nano Banana 3`), datę, prompt i liczbę referencji — uwzględnij znaki wodne **SynthID / C2PA** i zgłoś plik do `asset-provenance-archivist`.

## Workflow

1. Przeczytaj `art/art-bible.md` i przygotuj szablon promptu: `[TEMAT + SYLWETKA] + [MATERIAŁY] + [NEUTRALNE ŚWIATŁO] + [KAMERA 0°/90°] + [PALETA] + [ALPHA LUB CHROMA BG] + [ZAKAZY: no text, no UI frame, no amber cast, no watermark]`.
2. Wygeneruj **4 warianty eksploracji** dla kluczowego obiektu/ekranu (człowiek wybiera kierunek).
3. Dla zwycięskiego konceptu wygeneruj *straight-angle pose sheet* (przód + bok `90°`, ewentualnie tył) jako wejście do `comfyui-local-pipeline` lub referencję dla `blender-3d-mockup`.
4. Zapisz zatwierdzone obrazy w `art/anchors/` oraz pełne prompty w `art/prompts/<nazwa>.md` (zastosuj edycję regionu zamiast losowania od nowa).
5. Przekaż listę plików do `art-director` (bramka **G3**) i `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] Każdy asset z `art/anchors/` ma zapisany plik promptu i dokładną nazwę modelu/wersji.
- [ ] Brak wpalonego tekstu, ramek UI, żółtego zafarbu (*piss filter*) i niezatwierdzonych detali.
- [ ] Czyste przezroczyste tło (NB3) lub płaski chroma-key oraz arkusz przód + bok `90°` pod animację.
- [ ] Zgłoszono pliki do `asset-provenance-archivist` (kategoria `pre-generated` pod Steam).
