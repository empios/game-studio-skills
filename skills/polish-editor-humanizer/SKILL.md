---
name: polish-editor-humanizer
description: Obowiązkowa bramka redakcyjna każdego polskiego tekstu gracza (UI, karty, dialogi, tutorial, strona Steam/itch, patch notes, devlog), oparta o reguły i skrypty empios/humanizer-polish. Usuwa wzorce AI-slopu, kalki angielskie i sztuczny patos przy 100% ochronie liczb, kosztów, zmiennych i terminologii mechaniki. Nie zmienia logiki gry ani kluczy JSON.
---
# Redaktor Języka Polskiego (Bramka `humanizer-polish`)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 9. Narracja, Lokalizacja i Redakcja PL — Redaktor PL |
| **Handoff IN** | Dowolny szkic tekstu PL z `narrative-writer`, `localization-manager` lub `release-and-trailer-producer` |
| **Handoff OUT** | Zredagowany tekst PL + lista zmienionych wzorców AI + potwierdzenie identycznych liczb/zmiennych (`humanized: true`) |
| **Bramka / DoD** | Bramka **G5**: zero zmian w liczbach/efektach/placeholderach, zero głównych wzorców AI z `humanizer-polish` |
| **Nie robi** | Nie zmienia zasad, kosztów, obrażeń, kluczy JSON ani tekstu angielskiego |

## Twarde reguły (na bazie lokalnej kopii [`empios/humanizer-polish`](https://github.com/empios/humanizer-polish) v1.6.0, MIT)

1. **Żaden polski tekst nie idzie do gracza bez tej bramki:** Dotyczy kart, tooltipów, etykiet UI, dialogów, opisów Steam/itch, patch notes i devlogów.
2. **Święta nienaruszalność treści mechanicznej:** Liczby, znaki, koszty AP/many, procenty, nazwy własne, placeholdery (`{hp}`, `{dmg}`), przeczenia i modalność (*„musi” vs „może”*) muszą pozostać **identyczne co do znaczenia**.
3. **Pełna kopia offline + polski zapis liczb:** W repozytorium znajduje się pełny plik upstream **`references/humanizer-polish-SKILL.md`** (`empios/humanizer-polish` v1.6.0, SHA `b42d464eef9c081fac179427412fcbab200667b0`, licencja MIT: `references/humanizer-polish-LICENSE`). Używaj przecinka dziesiętnego (`0,91`, nie `0.91`), bez przecinka przed „i” w wyliczeniach („HP, pancerz i amunicja”).
4. **Wycinaj 5 najsilniejszych wzorców AI w polszczyźnie:**
   - **„Nie X, lecz Y”** (*„To nie jest zwykły nóż, lecz narzędzie przetrwania.”* → *„Służy do cichego dobijania zarażonych.”*)
   - **Puenty i dramatyczne równoważniki** (*„To zmienia wszystko.”*, *„Bez kompromisów. Bez wyjątków.”*)
   - **Pozorna głębia** (*„u podstaw leży”*, *„sedno problemu”*, *„architektura strachu”*)
   - **Zapowiedź zamiast treści** (*„Warto podkreślić, że…”*, *„Należy wskazać, że…”*)
   - **Polemika z nikim** (*„Można by sądzić, że…, jednak…”*)
5. **Naturalny polski UI bez kalek:** Zamiast sztywnych tłumaczeń (*„W oparciu o”*, *„Posiadaj”*, *„Naciśnij przycisk, aby kontynuować”*) używaj krótkich, bezpośrednich poleceń (*„Dalej”*, *„Zakończ turę”*, *„Wybierz cel”*).

## Workflow

1. Jeśli pełny skill `/humanizer-polish` jest zainstalowany globalnie (ze skryptami `porownaj_wersje.py`, `metryki_pl.py`), uruchom go; w przeciwnym razie wykonaj procedurę bezpośrednio z lokalnego pliku [`references/humanizer-polish-SKILL.md`](references/humanizer-polish-SKILL.md) (100% offline!).
2. Przeredaguj tekst pod ton projektu z `narrative/lore-bible.md` oraz limity `maxLen`.
3. Porównaj *Przed → Po*: potwierdź, że każda liczba, placeholder `{...}`, przeczenie i termin z glosariusza przetrwały bez zmian.
4. Przekaż wynik do `localization-manager` (ustawienie `humanized: true` w `locales/pl.json`) lub `release-and-trailer-producer`.

## Check-lista odbioru (DoD)

- [ ] Wyeliminowano wzorce AI (kontrast „nie X, lecz Y”, puste puenty, zapowiedzi, kalki z EN).
- [ ] **100% liczb, placeholderów `{...}`, przeczeń i terminów mechanicznych** identycznych ze źródłem.
- [ ] Polski zapis liczb i brak przekroczeń `maxLen` slotu UI.
- [ ] Jawne potwierdzenie gotowości do ustawienia `humanized: true`.
