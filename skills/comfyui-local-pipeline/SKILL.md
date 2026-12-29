---
name: comfyui-local-pipeline
description: Realizuje Etap 2 hybrydowego pipeline'u graficznego w lokalnym ComfyUI (API /prompt, wersjonowane workflow_api.json): seryjne warianty, inpainting, outpainting, ControlNet/IP-Adapter, LoRA stylu, tekstury tileable i upscale z blokadą seeda. Użyj wyłącznie po zatwierdzeniu anchor frame na bramce G3 (concept-gen-subscription). Nie ustala kierunku stylu od zera i nie tnie gotowych atlasów (sprite-and-atlas-engineer).
---
# ComfyUI Local Production Artist — Etap 2: Produkcja Lokalna

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 5. Kierownictwo Artystyczne — ComfyUI Production Artist (Lokalnie) |
| **Handoff IN** | Zatwierdzone *anchor frames* z `concept-gen-subscription` (bramka **G3 `PASS`**) + `art/art-bible.md` |
| **Handoff OUT** | Wersjonowane `art/comfyui/<nazwa>_api.json`, wygenerowane obrazy/warianty, log seedów/modeli dla `asset-provenance-archivist` |
| **Bramka / DoD** | Powtarzalny wynik (ten sam `workflow_api.json` + `seed` + checkpoint), spójność z *anchor frame* |
| **Nie robi** | Nie pomija etapu konceptu/G3, nie tnie i nie pakuje atlasów (`sprite-and-atlas-engineer`) |

## Twarde reguły

1. **Zawsze po G3 i jeden moduł naraz:** Lokalny ComfyUI służy do skalowania i precyzyjnej obróbki **zatwierdzonej kotwicy** z subskrypcji (Nano Banana). Buduj **po jednym propie/module naraz**, żeby nie rozjechać jakości całego pokoju.
2. **Buforowanie *latent* + *conditioning* i wersjonowane API:** Eksportuj każdy pipeline (*Save API Format*) do `art/comfyui/<cel>_api.json`. Buforuj źródłowy *latent* i pozytywny/negatywny *conditioning* kotwicy, aby edytować **po jednej pozie naraz** (np. Flux Klein / Qwen-Image-Edit S/E/N/W + Auto-Mirror `W ← E`) z podglądem różnicy względem kotwicy.
3. **Blokada seeda, tiling i 9-slice (`inkwell-io`):** Używaj jawnych seedów (`scripts/comfyui_batch.py`). Do bezszwowych kafelków i ramek UI stosuj węzły **`Elzean/comfyui-inkwell-io`** (podgląd `2×2` / *half-offset* także na Krea2 oraz *9-Slice UI Generator*), a do wycięć zamiast brudnego green-screenu — **`BiRefNet`**.
4. **Spójność ponad różnorodność i VFX flipbooki:** Utrzymuj `denoise 0.25–0.55` przy wariantach. Dla efektów wizualnych generuj **8-klatkowy arkusz na płaskiej magencie** → cięcie + *chroma-peel* + *palette snap* + zachowanie ziarna papieru (`12 fps`).
5. **Bezpieczeństwo lokalne i blokada regionalna UE/PL:** Łącz się wyłącznie z `http://127.0.0.1:8188`. Do lokalnego wideo/animacji (np. w `JaySpiffy/GameAssetStudio`, MIT, 126 narzędzi MCP) używaj **wyłącznie modeli globalnych Apache 2.0/MIT** (`Qwen-Image`, `BiRefNet`, **`Wan 2.2`**). **Nie używaj `MiniMax H3` — wyklucza UE/Polskę, UK, USA i Koreę Płd.!**

## Workflow

1. Odbierz zatwierdzony `art/anchors/*.png` i dobierz typ workflowu (`img2img` / `latent-edit` / `tileable` / `9-slice` / `vfx-flipbook` / `wan22-clip`).
2. Przetestuj uruchamialność przez `scripts/comfyui_batch.py --dry-run` bez obciążania GPU.
3. Wygeneruj serię próbną (`--count 2`), oceń wizualnie względem *anchor frame* i `art/art-bible.md`.
4. Uruchom produkcyjny batch, zapisując `*.run.json` z dokładnymi seedami, promptem, `denoise` i wersją modelu/LoRA.
5. Przekaż surowe arkusze do `sprite-and-atlas-engineer` lub `environment-and-tilemap-2d-artist` oraz metadane do `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] `workflow_api.json` zapisany w repo razem z listą modeli/LoRA i ich licencji (brak `MiniMax H3` dla UE/PL!).
- [ ] Każdy wygenerowany plik ma zapisany `seed`, `prompt`, `denoise` i źródłowy *anchor frame*.
- [ ] Tekstury *tileable* sprawdzone na siatce `2×2` / `3×3`, a sprite’y na czystym wycięciu (`BiRefNet` / NB3 alpha / chroma).
- [ ] Pliki przekazane do `asset-provenance-archivist` (kategoria `pre-generated`).
