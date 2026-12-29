---
name: godot-4
description: "Domyślny pakiet silnika dla Modułu 1 (Indie — 2D, 2.5D, 3D, desktop/web/mobile): Godot 4.x (linia 4.6-4.8+, MIT). Obejmuje architekturę scen/Node/Resource, typowany GDScript vs C#, TileMapLayer, Forward+/Mobile/Compatibility, Jolt Physics (default od 4.6), HDR/wasm64 (4.7+), Control/Theme UI, testy GUT/GdUnit4, CI headless export i integrację Steam/Web."
---
# Engine Pack: `Godot 4.x` (Domyślny silnik Indie)

| Pole | Wartość |
|---|---|
| **Pakiet** | `packs/engines/godot-4` — Główny silnik Modułu 1 (`--profile indie` / `indie-godot`) |
| **Licencja / koszt** | **MIT** (0% tantiem, pełna własność projektu) |
| **Handoff IN** | `design/gdd-systems.md`, makiety z **G2**, assety z Działu 2D/2.5D/3D (G3) |
| **Handoff OUT** | Projekt `project.godot` (przypięta wersja!), sceny `.tscn`, skrypty typowane, testy `GUT`/`GdUnit4`, skrypty CI eksportu |
| **Bramka / DoD** | Bramka **G4–G6**: `--headless --quit` bez błędów, zielone testy jednostkowe, powtarzalny eksport release, brak `.godot/` w gicie |
| **Nie robi** | Nie służy do produkcji AA/AAA z dużym otwartym światem UE5 (`packs/engines/unreal-engine-5`), nie zastępuje `gameplay-engineer` ani `game-ui-designer` |

## Twarde reguły (`Godot 4.x`, stan `12.2026`)

1. **Przypnij konkretną wersję `4.x` w repo:** Używaj aktualnej stabilnej linii (`4.6+`: **Jolt Physics** jako domyślny silnik fizyki 3D i `IKModifier3D`; `4.7+`: wyjście **HDR** na desktop/macOS/iOS/Wayland, `VirtualJoystick`, `AreaLight3D`, `AwaitTweener`, `wasm64`; nie przeskakuj na nową wersję w ostatnich tygodniach przed premierą!).
2. **Kompozycja > dziedziczenie + dane w `Resource`:** Trzymaj logikę w małych scenach/komponentach (`Node`), a definicje kart, wrogów, broni i poziomów w plikach `.tres` (`Resource`). Unikaj monstrualnych `autoload` singletonów z całym stanem gry.
3. **Typowany GDScript jako domyślny wybór:** Włącz ostrzeżenia dla nietypowanego kodu (`class_name`, jawne typy argumentów/zwrotów) — mniej błędów w runtime i lepsza wydajność. Wybieraj **C#** tylko wtedy, gdy zespół świadomie go potrzebuje (uwaga na ograniczenia eksportu web w C#!).
4. **Dobierz właściwy renderer i węzły `4.x`:**
   - `Forward+` (desktop 3D / `Steam Deck`), `Mobile` (Android/iOS/lżejsze 3D), `Compatibility` (OpenGL/WebGL2 — HTML5!).
   - Dla map 2D używaj **`TileMapLayer`** (zamiast przestarzałego `TileMap`); dla pixel artu ustaw `NEAREST` + całkowite skalowanie widoku (`integer`).
   - Dla interfejsu używaj węzłów **`Control` + `Theme` + 9-patch (`NinePatchRect`)**, `InputMap` (dynamiczne glify klawiatura↔pad) i `TranslationServer` (`.po`/CSV pod `localization-manager` + humanizery PL/EN!).
5. **Eksport Web / Steam & higiena gita:**
   - Ignoruj `.godot/` w `.gitignore`, commituj `project.godot` i pliki `*.import` (albo trzymaj deterministyczny import!).
   - Dla **Web HTML5** zdecyduj wcześnie: *single-threaded export* (łatwy hosting wszędzie) vs *multi-threaded* (wymaga nagłówków `COOP/COEP`!).
   - Dla **Steam** użyj `GodotSteam` (sprawdź licencję i zgodność z wersją `4.x`) + SteamPipe (`build-and-devops-engineer`).

## Workflow & CI

1. Utwórz `project.godot` z jawną architekturą (`scenes/`, `src/`, `resources/`, `assets/`, `locales/`, `tests/`) i przypiętą wersją eksport-szablonów.
2. Zdefiniuj czyste warstwy danych/symulacji testowalne **bez sceny graficznej** (`RefCounted` + `GUT` lub `GdUnit4`).
3. W CI (`build-and-devops-engineer`) użyj startera [`references/ci-and-gitignore.md`](references/ci-and-gitignore.md): `godot --headless --path . --quit` (smoke) → testy `GUT`/`GdUnit4` → `godot --headless --export-release <preset> <out>`.

## Check-lista odbioru (DoD)
- [ ] Przypięta wersja `Godot 4.x`, `.godot/` poza repo, wyłączone ciche błędy w logu `--headless --quit`.
- [ ] Typowany GDScript (lub uzasadniony C#), `TileMapLayer` dla 2D, właściwy renderer (`Forward+`/`Mobile`/`Compatibility`).
- [ ] Testy `GUT`/`GdUnit4` + zautomatyzowany eksport release w CI.
- [ ] UI oparte na `Control`/`Theme`/`NinePatchRect`, `InputMap` i `TranslationServer` z tekstami PL/EN po humanizerach.
