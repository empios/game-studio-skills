---
name: character-and-animation-2d-artist
description: Projektuje animacje 2D postaci i wrogów: arkusze kluczowych klatek (anticipation, contact, follow-through, recovery), pętle idle/walk/attack/hurt/death, timing sheet (FPS/ms) oraz opcjonalny podział cutout/warstwowy (front/back) przed cięciem przez sprite-and-atlas-engineer. Użyj po zatwierdzeniu makiety 2D (G2) i kotwicy postaci (G3). Nie pakuje atlasu (sprite-and-atlas-engineer) ani nie koduje maszyny stanów AI (game-ai-engineer).
---
# 2D Character & Animation Artist

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 3. Dział 2D — 2D Character & Animation Artist |
| **Handoff IN** | `art/mockups-2d/` (*scale lineup* + sylwetki, G2), *anchor frame* z Nano Banana (G3) |
| **Handoff OUT** | Paski/arkusze klatek (przez ComfyUI z ControlNet/pose lub cutout), `timing-sheet.json` (FPS, loop, event frames!) |
| **Bramka / DoD** | Płynna pętla bez „dryfu” stóp/tożsamości, wyraźne *anticipation* ataku, zaznaczone klatki zdarzeń (hit/step) |
| **Nie robi** | Nie tnie/chroma-peeluje arkusza (`sprite-and-atlas-engineer`), nie koduje zachowań AI (`game-ai-engineer`) |

## Twarde reguły

1. **Jedna kotwica + arkusze pod kątem prostym (`0°` / `90°`):** Nie generuj klatek niezależnie ani z widoków `3/4` (deformują długość kończyn!). Opracuj tabelę bitów (`frame, label, spacing, note, pose`) i arkusze **przód + dokładny bok `90°`**, oparte na *anchor frame* (`comfyui-local-pipeline` / `Wan 2.2`).
2. **Zasada 4 faz i śladów ruchu:** W ataku zawrzyj *anticipation* → *active/contact* → *follow-through* → *recovery*. Weryfikuj płynność ze stop-klatek przez **ghost strips, tory łuków nadgarstka/głowy i wykres prędkości** (1 gładki dzwon; szpilki = *pop*).
3. **Klatki zdarzeń i `foot slide < 3 mm`:** Oznacz dokładny numer klatki `footstep`, `impact` (pod `AudioEvent` / `FxEvent` / *hit-stop*) i `loop: true/false`. Stopy leżą na jednej linii bazowej, a ślizg stóp utrzymuj **`< 3 mm`**.
4. **Skalowalny ekwipunek modularny:** Zamiast kombinatorycznego 2D wybieraj: (a) tabelę kolejności warstw per kierunek + override na klatkę, (b) broń jako osobny sprite na *hand socket* per klatka, albo (c) **pre-rendering 3D-to-2D** (ortograficzna kamera w Blenderze + Rigify/Mixamo, np. *PolySprite* / *SpriteCast*).
5. **Kolejność przeglądu:** Oceniaj zawsze ***najgorszy kierunek najpierw, najniższy tier drugi, hero shot na końcu*** (wyłapuje np. brak płaszcza na ujęciu z tyłu!).

## Workflow

1. Zdefiniuj listę klipów z `design/gdd-systems.md` (`idle`, `walk`, `attack`, `hurt`, `death`) oraz tabelę bitów (`frame, label, spacing, note, pose`).
2. Przygotuj prowadnicę pozy przód/bok `90°` i wygeneruj pasek w `comfyui-local-pipeline` (albo pre-render 3D-to-2D / warstwy *cutout*).
3. Zapisz `timing-sheet.json` (indeksy klatek, czas trwania, markery `sfx`/`hit`, *hand sockets*) i przekaż surowe arkusze do `sprite-and-atlas-engineer`.
4. Po otrzymaniu `contact_sheet.png` sprawdź kolejno: najgorszy kierunek, najniższy tier, łuki ruchu, ślizg stóp i płynność pętli.

## Check-lista odbioru (DoD)

- [ ] Każdy klip ma tabelę bitów, FPS, `loop` i klatki zdarzeń (`footstep`/`impact`).
- [ ] Brak skoków tożsamości/kończyn; `foot slide < 3 mm`; gładki wykres prędkości (*ghost strips*).
- [ ] Ataki mają czytelną klatkę *anticipation* (*telegraphing*).
- [ ] Obejrzano najpierw najgorszy kierunek, a źródła zgłoszono do `asset-provenance-archivist`.
