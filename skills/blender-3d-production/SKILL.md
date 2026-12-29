---
name: blender-3d-production
description: Zamienia zatwierdzoną makietę z blender-3d-mockup w gotowy asset gry: retopologia, UV, texel density, wypalanie map (normal/AO/roughness), LOD0-2, eksport GLB/FBX i test round-trip. Użyj dopiero po statusie PASS na bramce G2. Nie tworzy makiet greybox od zera i nie zmienia proporcji bez zgody art-director.
---
# Blender 3D Production Artist (Retopo / UV / Bake / Export)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 4. Dział 3D — Production 3D Artist |
| **Handoff IN** | Zatwierdzony `*.blend` z `blender-3d-mockup` (bramka **G2 `PASS`**) + budżety z `art/art-bible.md` |
| **Handoff OUT** | `*.glb` / `*.fbx`, mapy PBR, manifest assetu, wyniki testu *round-trip* i zrzuty siatki/turntable |
| **Bramka / DoD** | Round-trip import bez błędów, liczba trójkątów <= budżet, nic z `REF`/`HIGH` w eksporcie |
| **Nie robi** | Nie omija makiety G2 (`blender-3d-mockup`), nie zmienia konceptu artystycznego (`art-director`) |

## Twarde reguły

1. **Tylko po G2:** Nie wykonuj retopologii, UV ani bake'u na niezatwierdzonej makiecie.
2. **Nieniszczący master:** Pracuj na kopiach dostawy; modyfikatory aplikuj wyłącznie przy eksporcie. W paczce GLB/FBX wysyłaj wyłącznie kolekcje `LOW`, `COLLISION`, `SOCKETS` (i `RIG_DEF`, jeśli animowany).
3. **Topologia pod funkcję (`>= 3` pętle na stawie PRZED riggingiem!):** Auto-meshe z Image-to-3D (`260k–26M` trójkątów / „smart mesh”) i ponowne teksturowanie siatki quadowej (np. `Tripo P2` → `Meshy`) niszczą stawy długimi trójkątami (`11.6×` rozciągnięcia na palcach!). Zawsze rób retopo i wstaw **min. `3` pętle krawędzi na każdym stawie przed riggingiem**; zablokuj triangulację przed wypalaniem map.
4. **Look-dev przeciw „plastikowym zabawkom” i *texel density*:** Nigdy nie zostawiaj domyślnego AI-materiału (`1` materiał, `roughness = 1.0`, brak normal mapy). Wykonaj *surface pass* per model: zróżnicowany `roughness`, `specular`, `bump`, brud w szczelinach, lekka desaturacja, metal tylko na metalu. Bezszwowe mapy PBR możesz generować w **`wrong-nebula/hypbr`** (MIT; opcjonalny `Depth Anything V2 Small` Apache 2.0 — **nie używaj wag `Apple Depth Pro` / `apple-amlr` w grach komercyjnych!**). Sprawdź szachownicę UV (*checker*).
5. **Test *round-trip* obowiązkowy:** Zaimportuj wyeksportowany plik `.glb` do pustej sceny Blendera i porównaj: liczbę trójkątów LOD0–2, wysokość (`±1%`), brak obiektów pod `Z = 0` i zgodność nazw tekstur/kości.

## Workflow

1. Otwórz zatwierdzony plik `.blend` i utwórz fazowe skrypty `build/02_retopo.py`, `03_uv_bake.py`, `04_export.py`.
2. Wykonaj retopo do `LOW` (`>= 3` pętle na stawach!) i utwórz `LOD1` / `LOD2` zachowując główną sylwetkę.
3. Rozłóż UV (szwy w naturalnych łączeniach), wypal mapy PBR (`normal`, `AO`, `roughness`, `baseColor` — udokumentuj OpenGL/DirectX), wykonaj *look-dev pass* na ciemniejszym świetle.
4. Zbuduj zamknięte siatki w `COLLISION` i punkty `SOCKETS`.
5. Wyeksportuj GLB/FBX, uruchom *round-trip* check, przekaż wpis do `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] Liczba trójkątów per LOD w granicach budżetu z `art-bible.md`; `>= 3` pętle krawędzi na każdym stawie przed riggingiem.
- [ ] Wykonano *look-dev pass* (zero plastiku `roughness = 1.0`); czysta szachownica UV, brak odwróconych normalnych.
- [ ] Brak obiektów z `REF`, `BLOCKOUT`, `HIGH`, `RIG_CTRL` oraz wag `apple-amlr` w eksporcie.
- [ ] *Round-trip* zaliczony + przekazano metadane do `asset-provenance-archivist`.
