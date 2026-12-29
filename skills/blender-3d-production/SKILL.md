---
name: blender-3d-production
description: Zamienia zatwierdzoną makietę z blender-3d-mockup w gotowy asset gry: retopologia, UV, texel density, wypalanie map (normal/AO/roughness), LOD0-2, eksport GLB/FBX i test round-trip. Użyj dopiero po statusie PASS na bramce G2. Nie tworzy makiet greybox od zera i nie zmienia proporcji bez zgody art-director.
---
# Blender 3D Production Artist (Retopo / UV / Bake / Export)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 2. Makiety i Produkcja 3D — Production 3D Artist |
| **Handoff IN** | Zatwierdzony `*.blend` z `blender-3d-mockup` (bramka **G2 `PASS`**) + budżety z `art/art-bible.md` |
| **Handoff OUT** | `*.glb` / `*.fbx`, mapy PBR, manifest assetu, wyniki testu *round-trip* i zrzuty siatki/turntable |
| **Bramka / DoD** | Round-trip import bez błędów, liczba trójkątów <= budżet, nic z `REF`/`HIGH` w eksporcie |
| **Nie robi** | Nie omija makiety G2 (`blender-3d-mockup`), nie zmienia konceptu artystycznego (`art-director`) |

## Twarde reguły

1. **Tylko po G2:** Nie wykonuj retopologii, UV ani bake'u na niezatwierdzonej makiecie.
2. **Nieniszczący master:** Pracuj na kopiach dostawy; modyfikatory aplikuj wyłącznie przy eksporcie. W paczce GLB/FBX wysyłaj wyłącznie kolekcje `LOW`, `COLLISION`, `SOCKETS` (i `RIG_DEF`, jeśli animowany).
3. **Topologia pod funkcję:** Ręczne pętle (*edge loops*) w stawach i krawędziach sylwetki; zablokuj triangulację **przed** wypalaniem map, żeby shading się nie rozjechał.
4. **Spójna *texel density*:** Jedna gęstość tekstury na rodzinę assetów; sprawdź dystorsję na renderze szachownicy (*checker*) przy stawach i krawędziach.
5. **Test *round-trip* obowiązkowy:** Zaimportuj wyeksportowany plik `.glb` do pustej sceny Blendera i porównaj: liczbę trójkątów LOD0–2, wysokość (`±1%`), brak obiektów pod `Z = 0` i zgodność nazw tekstur/koścień.

## Workflow

1. Otwórz zatwierdzony plik `.blend` i utwórz fazowe skrypty `build/02_retopo.py`, `03_uv_bake.py`, `04_export.py`.
2. Wykonaj retopo do `LOW` i utwórz `LOD1` / `LOD2` zachowując główną sylwetkę.
3. Rozłóż UV (szwy w naturalnych łączeniach), wypal mapy PBR (`normal`, `AO`, `roughness`, `baseColor` — udokumentuj konwencję kanału zielonego normal mapy OpenGL/DirectX).
4. Zbuduj zamknięte siatki w `COLLISION` i punkty `SOCKETS`.
5. Wyeksportuj GLB/FBX, uruchom *round-trip* check, przekaż wpis do `asset-provenance-archivist`.

## Check-lista odbioru (DoD)

- [ ] Liczba trójkątów per LOD w granicach budżetu z `art-bible.md`.
- [ ] Czysta szachownica UV, brak odwróconych normalnych i zbędnych wysp.
- [ ] Brak obiektów z `REF`, `BLOCKOUT`, `HIGH`, `RIG_CTRL` w pliku wyjściowym.
- [ ] *Round-trip* zaliczony + przekazano metadane do `asset-provenance-archivist`.
