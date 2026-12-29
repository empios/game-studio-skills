---
name: comfyui-local-pipeline
description: Realizuje Etap 2 hybrydowego pipeline'u graficznego w lokalnym ComfyUI (API /prompt, wersjonowane workflow_api.json): seryjne warianty, inpainting, outpainting, ControlNet/IP-Adapter, LoRA stylu, tekstury tileable i upscale z blokadą seeda. Użyj wyłącznie po zatwierdzeniu anchor frame na bramce G3 (concept-gen-subscription). Nie ustala kierunku stylu od zera i nie tnie gotowych atlasów (sprite-and-atlas-engineer).
---
# ComfyUI Local Production Artist — Etap 2: Produkcja Lokalna

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 3. Kierownictwo Artystyczne — ComfyUI Production Artist (Lokalnie) |
| **Handoff IN** | Zatwierdzone *anchor frames* z `concept-gen-subscription` (bramka **G3 `PASS`**) + `art/art-bible.md` |
| **Handoff OUT** | Wersjonowane `art/comfyui/<nazwa>_api.json`, wygenerowane obrazy/warianty, log seedów/modeli dla `asset-provenance-archivist` |
| **Bramka / DoD** | Powtarzalny wynik (ten sam `workflow_api.json` + `seed` + checkpoint), spójność z *anchor frame* |
| **Nie robi** | Nie pomija etapu konceptu/G3, nie tnie i nie pakuje atlasów (`sprite-and-atlas-engineer`) |

## Twarde reguły

1. **Zawsze po G3:** Lokalny ComfyUI służy do skalowania i precyzyjnej obróbki **zatwierdzonej kotwicy** z subskrypcji (Nano Banana) — nie do chaotycznego szukania stylu od zera.
2. **Wersjonowane workflowy API:** Eksportuj każdy pipeline w formacie *Save (API Format)* do `art/comfyui/<cel>_api.json` i odnotuj nazwy checkpointu, LoRA, ControlNet, IP-Adapter i custom nodes.
3. **Blokada seeda i powtarzalność:** Używaj jawnych seedów (`scripts/comfyui_batch.py`) i cache'owania pośrednich etapów; zapisuj metadane każdego batchu (`*.run.json`), żeby móc zregenerować pojedynczy kadr bez niszczenia reszty.
4. **Spójność ponad różnorodność:** Przekazuj *anchor frame* przez IP-Adapter / img2img / ControlNet (pose/depth/canny) i niskie `denoise` (`0.25–0.55` przy wariantach i inpaintingu).
5. **Bezpieczeństwo lokalnego serwera:** Domyślnie łącz się wyłącznie z `http://127.0.0.1:8188`; nie wystawiaj ComfyUI na publiczny interfejs i audytuj licencje wag checkpointów/LoRA przed użyciem komercyjnym.

## Workflow

1. Odbierz zatwierdzony `art/anchors/*.png` i dobierz odpowiedni typ workflowu (`img2img` / `inpaint` / `tileable` / `upscale` / `controlnet-pose`).
2. Przetestuj uruchamialność przez `scripts/comfyui_batch.py --dry-run` bez obciążania GPU.
3. Wygeneruj serię próbną (`--count 2`), oceń wizualnie względem *anchor frame* i `art/art-bible.md`.
4. Uruchom produkcyjny batch, zapisując `*.run.json` z dokładnymi seedami, promptem i wersją modelu.
5. Przekaż surowe arkusze do `sprite-and-atlas-engineer` (jeśli sprite/atlas) lub bezpośrednio do `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] `workflow_api.json` zapisany w repo razem z listą modeli/LoRA i licencji.
- [ ] Każdy wygenerowany plik ma zapisany `seed`, `prompt`, `denoise` i źródłowy *anchor frame*.
- [ ] Brak artefaktów szwu (dla tekstur *tileable*) i zgodność oświetlenia z `art-bible.md`.
- [ ] Pliki przekazane do `asset-provenance-archivist` (kategoria `pre-generated`).
