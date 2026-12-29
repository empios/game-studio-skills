# AGENTS.md — game-studio-skills

Przewodnik dla agentów rozwijających i używających tego repozytorium.

## Architektura i konwencje

1. **Format skilli (Agent Skills open standard):**
   - Każdy skill w `skills/<slug>/SKILL.md` oraz `packs/<grupa>/<slug>/SKILL.md`.
   - `name` w YAML musi być identyczny z nazwą katalogu (`kebab-case`, `a-z0-9-`, <= 64 znaki).
   - `description` <= 1536 znaków (budżet routingu 1% kontekstu!): maksymalnie 3 krótkie zdania — co robi, kiedy użyć oraz **czego NIE robi**.
   - `SKILL.md` <= 500 linii (docelowo 80–180 linii). Najważniejsze twarde reguły zawsze u góry (przetrwają kompakcję kontekstu).
   - Szczegółowe tabele, check-listy i długie przykłady przenoś do `references/*.md` (1 poziom głębokości).
   - Operacje deterministyczne (cięcie obrazów, kontrast, WAV, walidacja ABI, i18n, ledger) zamykaj w `scripts/`.
2. **Wymagane sekcje każdego skilla pracownika:**
   - Karta roli (Dział, Rola, Handoff IN, Handoff OUT, Bramka / DoD, **Nie robi**).
   - `Twarde reguły` (max 5–8 konkretnych reguł).
   - `Workflow` (ponumerowane kroki).
   - `Check-lista odbioru` (mierzalna bramka).
3. **Zero dryfu:**
   - Ten katalog jest jedynym źródłem prawdy. Nie edytuj skopiowanych `SKILL.md` w projektach gier — edytuj tutaj i uruchamiaj `scripts/sync_to_project.py`.
4. **Bezpieczeństwo łańcucha dostaw:**
   - Zero nieaudytowanych skryptów z sieci, zero automatycznych `npx skills add` w skryptach, zero sekretów/kluczy API w repozytorium (klucze tylko przez zmienne środowiskowe).
   - Nie kopiuj plików z repozytoriów na licencji `AGPL-3.0`, `LGPL-3.0` ani bez pliku licencji.

## Komendy weryfikacji (wykonuj po każdej zmianie)

```sh
python3 scripts/validate_skills.py
python3 -m py_compile scripts/*.py skills/*/scripts/*.py
```
