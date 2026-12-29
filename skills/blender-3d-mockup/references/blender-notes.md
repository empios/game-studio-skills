# Notatki techniczne Blendera (4.2+ / 4.5 LTS / 5.x headless)

## Wywołanie headless

```sh
blender --background --python skills/blender-3d-mockup/scripts/blockout_template.py -- \
  --out ./3d/bunker_door/renders \
  --save ./3d/bunker_door/bunker_door_blockout.blend \
  --engine CYCLES \
  --turntable 8
```

- **Workbench** nie wymaga GPU na macOS/Windows, ale na headless Linuxie (bez EGL/X11) często wymaga fallbacku `--engine CYCLES` (CPU, `samples=16` wystarcza dla szybkiego clay renderu!).
- Zawsze sprawdzaj dostępność opcji w bieżącej wersji Blendera (w serii `5.x` część nazw właściwości renderera i nodów została zmodernizowana względem `4.2`).

## Konwencje kolekcji (standard studia)

| Kolekcja | Zawartość | Czy trafia do eksportu GLB? |
|---|---|---|
| `REF` | Linijka kalibracyjna `2.0 m`, sylwetka człowieka, obrazki referencyjne | **NIE** |
| `BLOCKOUT` | Pierwotne bryły greybox (etap G2) | **NIE** (zamieniane na `LOW`) |
| `HIGH` | Rzeźba / high-poly do wypalania map | **NIE** |
| `LOW` | Finalna siatka gry (LOD0/LOD1/LOD2) | **TAK** |
| `COLLISION` | Zamknięte proste proxy kolizji (`UCX_*` / `COL_*`) | **TAK** |
| `SOCKETS` | Puste obiekty (`Empty`) na uchwyty, lufę, źródła światła | **TAK** |

## Co sprawdzać na renderach G2

1. Czy sylwetka odcina się jasno od tła na rozmiarze ekranowym z kamery gry?
2. Czy drzwi/korytarze mieszczą sylwetkę referencyjną `1.8 m` z zapasem na animację i kamerę?
3. Czy środek ciężkości, stopy/koła i zawiasy są na swoich miejscach i dotykają płaszczyzny `Z = 0`?
4. Czy zaznaczono w notatce wszystkie elementy *inferred* (niewidoczne na referencji 2D)?
