---
name: game-ui-designer
description: Projektuje i buduje dopracowane, diegetyczne UI wewnątrz gry (HUD, karty/dossier, minimapy, zasoby 9-slice WebP, motywy i czysty moduł układu engine_ui) po akceptacji makiety G2. Stosowany wyłącznie do warstwy wewnątrz gry — dla portali, launcherów, ustawień systemowych i stron marketingowych używaj anti-ai-slop-design. Nie tworzy wireframe'ów wstępnych (ui-wireframe-mockup).
---
# Diegetic Game UI Designer (`blood-engine` & gry 2D/web)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 6. UI, UX i Dostępność — Diegetic Game UI Designer |
| **Handoff IN** | Zatwierdzone makiety z `ui-wireframe-mockup` (G2 `PASS`), `art/art-bible.md` |
| **Handoff OUT** | Tokeny 3-warstwowe, tekstury 9-slice WebP + `manifest.json`, `engine_ui` / `blood-ui.css` + `ui-kit.html` |
| **Bramka / DoD** | `0` nakładającego się tekstu na `1280×720`, kontrast `>= 4.5:1`, `0` błędów konsoli, testy układu zielone |
| **Nie robi** | Nie projektuje portali/stron/SaaS chrome (`anti-ai-slop-design`) ani makiet od zera (`ui-wireframe-mockup`) |

> **Kontrakt arbitrażowy z `anti-ai-slop-design`:** Ten skill rządzi wyłącznie **diegetyczną warstwą w grze** (HUD, karty/dossier, panele sprzętowe, minimapy, `BloodCanvasUI`). Warstwa *chrome* (launchery jak `hub.html`, strony gier, ustawienia systemowe, narzędzia dev) należy do `anti-ai-slop-design`. Nawet w diegetyce zachowuj powściągliwość: max 1 akcent ostrzegawczy naraz, czytelny kontrast `>= 4.5:1`, brak zbędnego szumu na liczbach (`tabular-nums`).

## 1. Doktryna anty-kliszowa

- **Bez klonów gatunkowych:** Nie kopiuj estetyki Hearthstone (owalne portrety, niebieskie kryształy, błyszczące złoto) do horroru, sci-fi ani gier taktycznych.
- **Zero fioletowego AI-slopu i ścian tekstu:** Bez neonowego fioletu, tęczowych obramowań, gradientowych nagłówków, pulsujących pigułek ani *„paragraphs of purple text”* — podawaj krótkie, skanowalne wartości z czytelnym wyróżnieniem odstępstw (na kartach: krótki efekt na przodzie, notatka fabularna na rewersie!).
- **„Draw the UI like a sprite”:** W pixel arcie i stylizowanym 2D dawaj ramkom UI tę samą skalę pikseli (wyłącznie całkowitą, np. `4×` w 1080p), obrys `1 art-pixel`, ścięte rogi i światło z lewego górnego rogu co sprite’y — menu nie może „wisieć” nad grą.
- **Diegetyka z umiarem (bez tanich hintów):** Zamiast luźnych podpowiedzi (`"E / Space: next"`) używaj diegetycznych fiszek/malowanych keycapów osadzonych w świecie gry — i **przełączaj glify dynamicznie (klawiatura ↔ pad)**.
- **Pierwsze wrażenie menu głównego:** Zawsze umieszczaj **czytelny tytuł/logo + subtelne ożywienie tła** (w koordynacji z `animation-and-rigging-artist`, respektując `prefers-reduced-motion`). Nie pokazuj waluty meta-progresji ani questów na głównym menu od pierwszej sekundy (fałszywy sygnał P2W).
- **Zero kolizji tekstu:** Jawne prostokąty przy `1280×720` (`margin >= 16px`, `gap >= 8px`, `tabular-nums` dla liczb dynamicznych).

## 2. System 3-warstwowych tokenów i motywów

1. **Tier 1 (Material Palette):** obsydian, ciemna oliwkowa stal, szczotkowany metal, utleniony mosiądz/bursztyn, pergamin, sygnałowy szkarłat, serum teal, bio-chartreuse.
2. **Tier 2 (Semantic Roles):** `--ui-bg-void`, `--ui-bg-panel`, `--ui-bg-elevated`, `--ui-border-edge`, `--ui-border-accent`, `--ui-text-primary`, `--ui-text-muted`, `--ui-accent-primary`, `--ui-accent-danger`, `--ui-accent-warn`, `--ui-accent-ok`.
3. **Tier 3 (Component Tokens):** `--btn-bg`, `--btn-border`, `--bar-track`, `--slot-bg`, `--panel-frame-slice`, `--density-pad`, `--density-gap`.

Wbudowane motywy bazowe (dla `blood-engine`): `bsl4`, `amber`, `sepia`, `crt`.

## 3. Pipeline assetów 9-slice i tekstur materiałowych

Przez deterministyczny generator (np. `scripts/generate-ui-assets.py`, Pillow) lub hybrydę **Nano Banana → ComfyUI**:
- **Nigdy nie wpalaj tekstu ani liczb w ramki i przyciski.** Środek musi być spokojny i ciemny (`>= 4.5:1`).
- **Jedna gramatyka materiału na zestaw:** szczotkowana anodowana stal, subtelne rysy, matowe ziarno, ścięte narożniki 45°, dyskretne matowe nity — zero neonowego poświaty.
- **Zestaw modułowy:** `ui_panel_frame.webp` (symetryczny 9-slice), `ui_surface_steel.webp` (tileable), `ui_button_plate.webp`, `ui_card_dossier.webp` (`3:4`), `ui_slot_bezel.webp`, `ui_crest_blood.webp`, `ui_hazard_tape.webp` *(opt-in tylko w ostrzeżeniach in-game!)*, `ui_scanline_overlay.webp` *(ultra-subtelne szkło)*.
- Zapisuj jako lean **WebP** (`quality=84–90`), wpisuj wymiary i marginesy 9-slice do `manifest.json`, i łącz z wektorowymi ikonami SVG/Canvas (`BloodIcons`).

## 4. Dwuwarstwowa architektura silnika (`blood-engine`)

1. **Czysty pakiet Blood (`ui/`, `engine_ui`, `caps: []`):** `theme.blood`, `layout.blood` (`Rect`, `AnchorPreset`, `hbox`/`vbox`/`grid`, `clamp_rect_inside`), `widgets.blood` (płaskie `UiTree`, `hit_test`, fokus, `UiDrawCmd` → `SnapshotBuf`). Testy + `std.Tape`: zero nakładania się rodzeństwa, zawieranie w granicach, skończone współrzędne, wyłączone widgety nigdy nie reagują.
2. **Cienki renderer Web (`web/ui/`):** `@layer reset, tokens, themes, surfaces, components, overlays, utilities;`, `:not(:disabled)`, `tabular-nums`, natywny `<dialog>`, `overscroll-behavior: contain`, `prefers-reduced-motion: no-preference`, brak błysków `> 3 Hz`, nieprzycinany `:focus-visible`.

## Check-lista odbioru (DoD)

- [ ] Makieta `ui-wireframe-mockup` miała wcześniej `PASS` (G2).
- [ ] Interaktywny showcase (`ui-kit.html`) działa na wszystkich motywach, gęstościach, `<dialog>` i Canvas 2D.
- [ ] Testy układu/silnika zielone (`blood check`, `blood lint` = 0, `blood test`).
- [ ] Przejazd `playtest-visual-reviewer` na `1280×720`: `0` błędów konsoli, `0` zepsutych SVG/obrazów, `Esc` zamyka modal, zrzuty sprawdzone wizualnie.
