---
name: technical-artist-tools
description: "Moduł AA — Technical Artist & Pipeline/Tools Engineer (ArtOps): automatyzuje import assetów, walidatory budżetów (rozmiar tekstur, texel density, LOD0-2, kolizje, brak RIG_CTRL), skrypty narzędziowe do Blendera/silnika oraz shader presets dla zespołu przy >50-100 assetach."
---
# Technical Artist & Tools / Pipeline (`ArtOps` — Moduł AA)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/aa` — Techniczny Artysta & Pipeline/Tools |
| **Handoff IN** | `art/art-bible.md`, budżety techniczne z `save-input-and-perf-engineer`, wzorce z `blender-3d-production` / `sprite-and-atlas-engineer` |
| **Handoff OUT** | Automaty importu/eksportu, walidatory assetów CI, *shader presets*, skrypty Blendera/silnika |
| **Bramka / DoD** | Bramka **G3–G6**: `0` ręcznego pilnowania budżetów; automatyczny raport błędnych tekstur/LOD/kolizji |
| **Nie robi** | Nie rysuje *key artu* (`concept-gen-subscription`), nie ustawia oświetlenia scen (`graphics-and-lighting-engineer`) |

## Twarde reguły

1. **Automatyzuj od `~50–100` assetów:** Ręczna kontrola *texel density*, nazewnictwa i LOD zawsze się rozjeżdża — napisz deterministyczny walidator uruchamiany przed commitem lub w CI (`build-and-devops-engineer`).
2. **Spójne *presets* zamiast dowolnych shaderów:** Udostępnij zespołowi zamkniętą bibliotekę *master materials* z jawnymi parametrami (żeby `roughness` czy skala tekstur nie dryfowały między autorami).
3. **Czysty eksport `Blender → silnik`:** Skrypt eksportu musi automatycznie usuwać `RIG_CTRL`, sprawdzać *transforms applied*, poprawne UV, nazwy kolizji (`UCX_`) i wygenerować/sprawdzić `LOD0–2`.
4. **Jedna konwencja nazewnictwa:** Wymuszaj prefiksy (`T_`, `M_`, `SM_`, `SK_`, `AN_`) i limity rozdzielczości per kategoria (tło vs *hero prop*).

## Workflow

1. Odbierz budżety pamięci/trójkątów/tekstur z `art-bible.md` i `save-input-and-perf-engineer`.
2. Zbuduj skrypty importu i `validate_assets` sprawdzające *texel density*, `alpha`, *power-of-two*, LOD i kolizje.
3. Przygotuj *master shaders* / *presets* spójne z językiem powierzchni (`one surface language`).
4. Przekaż raporty błędów do `environment-3d-biome-artist` / `blender-3d-production` i podepnij check do CI.

## Check-lista odbioru (DoD)

- [ ] Automatyczny walidator assetów działa w jednej komendzie / CI i blokuje przekroczenia budżetu.
- [ ] Eksport z Blendera usuwa kontrolki `RIG_CTRL` i weryfikuje kolizje oraz `LOD0–2`.
- [ ] Biblioteka *shader presets* dokumentuje dozwolone parametry i limity *draw calls*.
