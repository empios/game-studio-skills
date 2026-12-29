---
name: unreal-engine-5
description: "Domyślny pakiet silnika dla Modułów 2 i 3 (AA / AAA): Unreal Engine 5.x (linia 5.8 z 06.2026: Substrate, MegaLights, Lumen Lite, Mesh Terrain, Dataflow, Chaos Cloth/Destruction). Obejmuje podział C++ vs Blueprint, GAS, Enhanced Input, CommonUI, World Partition/OFPA, PSO precaching, Unreal Insights, lockowanie binarnych .uasset (Perforce/LFS) i RunUAT BuildCookRun CI."
---
# Engine Pack: `Unreal Engine 5.x` (Domyślny silnik AA / AAA)

| Pole | Wartość |
|---|---|
| **Pakiet** | `packs/engines/unreal-engine-5` — Główny silnik Modułów 2 i 3 (`--profile aa`, `aa-multiplayer`, `aaa`) |
| **Handoff IN** | `design/gdd-systems.md`, `art/art-bible.md`, `packs/aa/*` (`ArtOps`, lighting, 3D biomes, combat, camera), `packs/aaa/*` (cert, VO, physics) |
| **Handoff OUT** | Projekt `.uproject` (przypięta wersja!), moduły C++ + czyste Blueprinty, `CommonUI`, `World Partition`, profilowanie `Unreal Insights`, pipeline `RunUAT` |
| **Bramka / DoD** | Bramka **G4–G6**: zero `stutter` kompilacji shaderów (PSO precaching!), stałe `ms/pass` w `Unreal Insights`, zielony `BuildCookRun`, zablokowana wersja silnika |
| **Nie robi** | Nie stosuj do prostych gier 2D indie lub gier *via WWW* (`godot-4` / `web-games`), nie zastępuje `gameplay-engineer` ani `graphics-and-lighting-engineer` |

## Twarde reguły (`Unreal Engine 5.x`, stan `12.2026`)

1. **Przypnij wersję silnika — zero aktualizacji „w czwartek przed deadlinem”:** `UE 5.8` (wyd. `06.2026`) jest główną referencyjną linią końcową serii UE5 (`Mesh Terrain`, produkcyjne **`MegaLights`**, **`Lumen Lite`**, `Substrate` od `5.7`, produkcyjne **`Dataflow`** i **`Chaos Cloth / Destruction`**). Każdy upgrade rób na osobnym branchu w kolejności: `compile → plugins (.uplugin EngineVersion!) → content load → render → package → profile`.
2. **C++ = rdzeń i dane, Blueprinty = kompozycja i iteracja:** Trzymaj systemy krytyczne (symulacja, sieć, ekonomia, `GAS` / *Gameplay Ability System*, pętle `Tick`, `PrimaryDataAsset`) w **C++**, a Blueprinty wykorzystuj do łączenia klas, UI, audio/VFX i szybkich prób designerów. Zero gigantycznego *Blueprint spaghetti* na `Event Tick`!
3. **Standardowe podsystemy UE5 zamiast wymyślania koła:**
   - **Sterowanie i dostępność:** `Enhanced Input` + **`CommonUI`** (automatyczne przełączanie glifów klawiatura↔pad i nawigacja konsolowa!).
   - **Światy AA/AAA:** `World Partition` + `One File Per Actor` (`OFPA`) + `HLOD` + `Data Layers`.
   - **Multi/sieć:** *Replication Graph* / *Iris*, autorytatywny serwer (`packs/multiplayer/`).
4. **Wydajność, `PSO Precaching` i budżety `ms`:**
   - **Eliminuj *shader compilation stutter*:** włącz `PSO Precaching` i testuj pierwszy run na czystym cache!
   - Profiluj `Nanite`, `Lumen` / `Lumen Lite`, `MegaLights` i `Substrate` narzędziem **`Unreal Insights`** (oraz *stat gpu / memreport*); przygotuj jawne profile `Scalability` (`Low / Medium / High / Epic`) pod `min-spec` (`packs/aa/graphics-and-lighting-engineer`).
5. **Kontrola wersji plików binarnych (zero konfliktów `.uasset`!):**
   - Dla zespołu `>= 2` osób użyj **Perforce (P4V)**, Plastic SCM albo **Git LFS z file locking** dla `.uasset` i `.umap` — binarnych assetów UE **nie da się ręcznie mergować**!
   - Wymuszaj konwencje nazewnictwa (`SM_`, `SK_`, `T_`, `M_`, `MI_`, `BP_`, `DA_`, `WBP_`) przez walidator `packs/aa/technical-artist-tools`.
6. **Tantiemy i licencja komercyjna Epic Games:** Przed premierą komercyjną zweryfikuj aktualne warunki licencji Unreal Engine (próg przychodowy / tantiemy / *custom seat license*) w `bizdev-publishing-and-ip-manager` i `compliance-and-rating-officer`.

## Workflow & CI

1. Załóż repo z przypiętym `EngineAssociation`, LFS/Perforce lockingiem oraz strukturą `Source/`, `Content/<Game>/`, `Config/`, `Plugins/`.
2. Skonfiguruj LFS/lockowanie i CI według [`references/gitattributes-and-runuat.md`](references/gitattributes-and-runuat.md): testy `Unreal Automation Framework` oraz cook/package bez GUI przez **`RunUAT BuildCookRun`** (`build-and-devops-engineer`).
3. Przed G4 i G6 wykonaj przelot profilujący w **`Unreal Insights`** na docelowym sprzęcie `min-spec` + weryfikację certyfikacji konsol (`packs/aaa/console-porting-and-cert-qa`).

## Check-lista odbioru (DoD)
- [ ] Przypięta wersja `UE 5.x`, działające lockowanie `.uasset`/`.umap` i zweryfikowany brak ostrzeżeń krytycznych w `.uplugin`.
- [ ] Logika krytyczna w C++ (`GAS` / `DataAssets`), sterowanie przez `Enhanced Input` + `CommonUI`.
- [ ] Włączone `PSO Precaching`, pomiary `Unreal Insights` i profile `Scalability` (`Low–Epic`) w budżecie.
- [ ] Zielony `RunUAT BuildCookRun` + testy `Automation` w CI oraz sprawdzona licencja Epic przed wydaniem.
