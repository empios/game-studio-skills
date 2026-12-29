# Contributing / Współpraca

Dziękujemy za chęć rozwoju `game-studio-skills`.

## Zasady dodawania lub edycji skilli
1. Jeden skill = jedna konkretna czynność (`skills/<slug>/SKILL.md` dla rdzenia `indie`, `packs/<grupa>/<slug>/SKILL.md` dla rozszerzeń).
2. Przestrzegaj konwencji z [`AGENTS.md`](AGENTS.md):
   - `name` w YAML identyczny z nazwą katalogu (`kebab-case`, `<= 64` znaków),
   - `description` `<= 1536` znaków (co robi, kiedy użyć, czego **nie** robi),
   - `SKILL.md` `<= 500` linii (dłuższe tabele przenoś do `references/`, narzędzia do `scripts/`),
   - wymagane sekcje: Karta roli (`Handoff IN/OUT`, `Nie robi`), `Twarde reguły`, `Workflow`, `Check-lista odbioru (DoD)`.
3. Nie dodawaj plików na licencjach `AGPL-3.0`, `LGPL-3.0` ani bez jawnej licencji.
4. Jeśli zmieniasz routing, progi prawne lub usuwasz ścieżki, zaktualizuj [`evals/studio-eval-cases.json`](evals/studio-eval-cases.json).

## Lokalne sprawdzenie przed PR
```sh
python3 scripts/validate_skills.py
python3 scripts/run_evals.py
python3 -m py_compile scripts/*.py skills/*/scripts/*.py packs/*/*/scripts/*.py
python3 scripts/smoke_test_tools.py
```
