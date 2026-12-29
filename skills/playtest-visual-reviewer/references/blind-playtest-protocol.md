# Protokół Ślepego Playtestu z Ludźmi (uzupełnienie QA automatycznego)

Automaty (`playtest-visual-reviewer` / `qa-formal-and-soak-tester`) wyłapują błędy konsoli, regresje i kolizje UI. **Nie wykryją**, czy gracz rozumie cel, czy bawi się po 20 minutach ani gdzie czuje frustrację.

## 1. Rozróżnienie 3 etapów testowania

| Etap | Kto testuje | Cel | Ważna reguła |
|---|---|---|---|
| **1. Wewnętrzny / prywatny QA** | Zespół / testerzy z briefem | Błędy, stabilność, kompletność mechanik | Mogą czytać specyfikację (*RTFM*). |
| **2. Publiczny playtest** | Docelowi gracze spoza znajomych | Ślepe punkty, onboarding, fun, balans | **Minimum kontekstu**, brak tłumaczenia zasad. |
| **3. Oficjalne demo** | Rynek (Steam / itch / targi) | **Marketing i konwersja wishlist** | To nie test! Zero zepsutych poziomów; **krótsza wersja na targi** niż do domu. |

## 2. Zasada „zamknij się i patrz”

1. **Zdefiniuj docelowego gracza** (co lubi, czego nie znosi, jakie gry już kupił) — rekrutuj poza rodziną i przyjaciółmi.
2. **Daj wyłącznie niezbędny kontekst** — jeśli gra wymaga długiego wykładu przed startem, to już jest wynik testu!
3. **Nie tłumacz, nie ratuj, nie broń się** w trakcie sesji. Interweniuj dopiero przy hard-locku albo gdy tester wprost poprosi po dłuższej próbie.
4. **Notuj strukturalnie** (z timestampem): gdzie gracz się waha lub gubi, gdzie widać frustrację/nudę, gdzie widać autentyczną frajdę, czy zauważył cel i czy potrafił wrócić po błędzie.
5. **Sprawdź oba urządzenia wejścia** (klawiatura vs pad) oraz pierwsze wrażenie na menu głównym (czy widać tytuł, czy UI nie sugeruje fałszywego P2W).

## 3. Agregacja: macierz `Częstotliwość × Wpływ`

- Grupuj obserwacje po **liczbie testerów** (częstotliwość) oraz **wpływie** (blokuje postęp / psuje odczucie / drobiazg).
- **Na etapie prototypu:** wyrzucaj lub radykalnie zmieniaj mechaniki, które stale zawodzą.
- **Od *Vertical Slice* (G4+):** skup się głównie na klarowności, kierowaniu wzrokiem, timingu i usuwaniu tarć.
