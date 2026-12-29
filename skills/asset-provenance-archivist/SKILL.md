---
name: asset-provenance-archivist
description: Prowadzi rejestr pochodzenia i licencji każdego assetu (assets/provenance-ledger.json): obrazy z Nano Banana i ComfyUI, modele z Blendera, fonty, audio i zasoby CC0, a następnie audytuje folder scripts/audit_provenance.py. Użyj po dodaniu dowolnego assetu i przed bramką G6. Nie udziela porady prawnej (compliance-and-rating-officer).
---
# Archiwista Licencji i Provenance AI

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 5. Kierownictwo Artystyczne — Asset Provenance Archivist |
| **Handoff IN** | Każdy nowy obraz, font, model 3D, plik audio lub skrypt proceduralny |
| **Handoff OUT** | Zaktualizowany `assets/provenance-ledger.json` + wynik `scripts/audit_provenance.py` (`0` nieznanych plików) |
| **Bramka / DoD** | Bramka **G3 / G6**: 100% plików w folderach assetów ma wpisane źródło, licencję i kategorię AI |
| **Nie robi** | Nie ocenia PEGI ani RODO (`compliance-and-rating-officer`), nie generuje assetów |

## Twarde reguły

1. **Zero anonimowych plików w buildzie:** Każdy plik graficzny/dźwiękowy/font/3D w `assets/` lub `web/assets/` musi mieć wpis w `provenance-ledger.json` (szablon: `templates/assets-provenance-ledger.example.json`).
2. **Klasyfikacja pod Steamworks AI Disclosure (01.2026):** Rozróżniaj dokładnie: `none` (proceduralny skrypt / ręczne / CC0), `pre-generated` (Nano Banana / ComfyUI dostarczone w buildzie), `live-generated` (AI działające podczas gry!).
3. **Pełny łańcuch dla hybrydowego artu:** Jeśli obraz przeszedł Nano Banana → ComfyUI → edycja ręczna / Pillow, zapisz **wszystkie** etapy i pole `humanWork`.
4. **Czerwona flaga licencyjna i regionalna (UE/PL):** Natychmiast blokuj `AGPL-3.0`, `NC`/`SA`, wagi badawcze **`apple-amlr`** (np. `Apple Depth Pro`), moduły wykluczające UE/Polskę (**`MiniMax H3` wyklucza UE/UK/USA/KR!**) oraz darmowe plany bez praw komercyjnych (m.in. **Recraft, Suno, AIVA, Luma AI, Cascadeur**). Szczegóły: `skills/compliance-and-rating-officer/references/pegi-2026-and-steam-ai.md`.

## Workflow

1. Przy każdym nowym assetcie dopisz rekord (`path`, `tool`, `model`, `seed`/`promptRef`, `aiCategory`, `humanWork`, `license`, `steamDisclosureRequired`).
2. Uruchom:
   ```sh
   python3 scripts/audit_provenance.py web/assets assets/provenance-ledger.json
   ```
3. Usuń z projektu lub wyjaśnij każdy plik oznaczony jako `UNTRACKED` albo `RISK`.
4. Przekaż czysty raport do `compliance-and-rating-officer` przed bramką **G6**.

## Check-lista odbioru (DoD)

- [ ] `audit_provenance.py` zwraca kod wyjścia `0` (`0` nieudokumentowanych plików).
- [ ] Każdy font ma zapisaną licencję (np. OFL 1.1) i ścieżkę do pliku licencji.
- [ ] Każdy asset z Nano Banana / ComfyUI ma flagę `steamDisclosureRequired: true`.
