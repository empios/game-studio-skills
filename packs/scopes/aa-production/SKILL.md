---
name: aa-production
description: Pakiet kontekstowy poziomu AA (10-50 osób, większe gry 3D, RPG/narrative, >50-100 assetów). Rozszerza rdzeń indie-core o role: Technical Artist / Tools (ArtOps), Graphics & In-Engine Lighting Artist, 3D Environment/Biome/Prop Artist, Quest/Mission & Dialogue Branching Systems Designer, Combat & Encounter Designer, Camera & Cinematics oraz UX Researcher (UXR). Ładuj wyłącznie dla projektów AA/AAA (--profile aa lub aaa).
---
# Moduł AA — Specjaliści Skalowanej Produkcji 3D, RPG i Pipeline’u

> **Pakiet opcjonalny:** ładuj po zamknięciu rdzenia `indie-core` (`--packs scopes/aa-production` lub `--profile aa`) dla produkcji średniej skali (`10–50` ról/większe 3D/RPG/akcja).

## 1. Technical Artist & Tools / Pipeline Engineer (`ArtOps`)
- Gdy liczba assetów przekracza `~50–100`, buduj **automatyczne importery, walidatory budżetów** (rozmiar tekstur, *texel density*, LOD0–2, kolizje, brak `RIG_CTRL`), skrypty narzędziowe do Blendera/silnika i *shader presets* dla zespołu.

## 2. Graphics / Rendering Programmer & In-Engine Lighting Artist
- Oddziel dokument nastroju (`color-script-and-lighting-mood`) od oświetlenia **w silniku**: wybór `Forward` vs `Deferred`, ekspozycja HDR, *lightmap bake / probes / GI*, profile jakości `Low / Medium / High`, *wet surfaces* w deszczu i budżet `ms` per pass (`<= 1–4 ms`).

## 3. 3D Environment, Biome & Hero Prop Specialist
- Zamiast pojedynczych scen twórz **modułowe kity architektury**, *trim sheets*, *foliage* (z wiatrem i LOD), *decals* śladów ludzkiej aktywności i *environmental storytelling* (każdy kąt pokoju opowiada, kto tu żył). Oddziel *hero props* od taniego tła.

## 4. Quest, Mission & Dialogue Systems Designer
- Projektuj **graf zadań i flag stanu** (warunki wejścia, rozgałęzienia, ***fail-safes* przeciw *soft-lockom*** — np. co jeśli gracz zgubi lub sprzeda kluczowy przedmiot?). Drzewa dialogów i *barks* zapisuj w ustrukturyzowanym formacie (`Ink` / `Yarn` / JSON) przekazywanym do `narrative-writer` oraz humanizerów PL/EN.

## 5. Combat & Encounter Designer
- Rozpisuj **budżety `DPS / TTK`**, fazy bossów (czytelne eskalacje: 1 mechanika → 2 mechanika → obie naraz!), okna *dodge / parry / i-frames*, kompozycje fal wrogów i dystans *telegraphingu* (osobno od globalnej ekonomii `economy-balancer`).

## 6. Camera Systems & Cinematics / Storyboard Artist
- **Kamera gameplayowa:** jawne *damping*, *look-ahead*, *occlusion fade/pull-in*, stabilna przy skrajnych prędkościach i wyłączalny ruch pod dostępność (`motion sickness`).
- **Przerywniki:** prosty *storyboard* → *blocking* kamer → płynne przejście `gameplay ↔ cutscene` (bez skoku kadru i zawsze z opcją **Skip**!).

## 7. Games User Researcher (`UXR`)
- Rozszerz `blind-playtest-protocol.md` o ustrukturyzowane **badania użyteczności**: zadania bez podpowiedzi, mapy cieplne zgonów/wahania, ankiety po sesji i oddzielny raport syntezy niezależny od autorów mechaniki.

## Check-lista odbioru (DoD)
- [ ] Pipeline assetów posiada zautomatyzowany check budżetów i *texel density* (zero ręcznego zgadywania).
- [ ] Profile jakości grafiki `Low / Med / High` sprawdzone w silniku; brak *soft-locków* w grafie zadań/dialogów.
- [ ] Każdy boss/encounter ma udokumentowany budżet `TTK` i czytelne fazy.
- [ ] Kamera nie przenika przez ściany i posiada opcję ograniczającą chorobę lokomocyjną; cutscenki można pominąć.
