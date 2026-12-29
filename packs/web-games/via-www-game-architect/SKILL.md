---
name: via-www-game-architect
description: "Pakiet gier via WWW (browser/async RPG w stylu sfgame, gladiatus, ogame): architektura server-authoritative HTTP/REST + PostgreSQL ACID, leniwe timery UTC (lazy evaluation ends_at), idempotentność i blokady transakcyjne (SELECT FOR UPDATE przeciw dupe/double-click), deterministyczny server-side battle replay, bezpieczeństwo web (HttpOnly cookies, CSRF, CSP, IDOR, rate limit, anti-multi/bot), PWA mobile-first (390x844 + 1280x720) i Web Vitals."
---
# Via-WWW & Async Browser Game Architect (`sfgame`-like)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/web-games` — Architektura Gier *via WWW* (Przeglądarkowe Async RPG) |
| **Handoff IN** | `design/game-brief.md` lub `studio/takeover-audit.md`, pętla i ekonomia z `async-rpg-loop-and-guilds-designer`, wymogi prawne `compliance-and-rating-officer` |
| **Handoff OUT** | ADR stacku *via WWW* (HTTP/REST + DB + PWA), schemat transakcyjny timerów/ekwipunku/walk, kontrakt `BattleLog`, check-lista bezpieczeństwa web & *mobile-first* |
| **Bramka / DoD** | Bramka **G1–G6**: `0` logiki czasu/złota/walki w kliencie, testy równoległych żądań (*race condition / dupe*) `PASS`, bezpieczeństwo sesji/CSRF/IDOR `PASS`, układ działa na `390×844` i `1280×720` |
| **Nie robi** | Nie projektuje krzywych XP, karczmy ani zasad wojen gildii (`async-rpg-loop-and-guilds-designer`), nie robi netcode’u real-time 60 Hz (`packs/multiplayer/multiplayer-games`), nie projektuje stylu ikon/ramek (`game-ui-designer`) |

## Twarde reguły

1. **Czas i prawda żyją wyłącznie na serwerze (*lazy evaluation* UTC):**
   - Nigdy nie ufaj `Date.now()` w przeglądarce! Zapisuj `started_at` / `ends_at` w **UTC** w bazie danych (`PostgreSQL`).
   - Zamiast ciężkich `cronów` co sekundę obliczaj energię, regenerację kopalni, koniec warty i dostępność misji **leniwie na serwerze** przy każdym żądaniu gracza; prawdziwe joby w tle (reset dzienny, wojny gildii, sezony) uruchamiaj idempotentnie z blokadą (*advisory lock*).
2. **Transakcje ACID przeciw *dupe* i podwójnemu kliknięciu:**
   - Każda mutacja złota, waluty premium, ekwipunku, sklepu lub odbioru nagrody musi działać w transakcji DB z `SELECT ... FOR UPDATE` (lub atomowym `UPDATE ... WHERE amount >= cost`) oraz kluczem **`Idempotency-Key`**.
   - **Obowiązkowy test:** `10` równoległych żądań „sprzedaj miecz” / „odbierz nagrodę” / „kup miksturę” musi wykonać akcję **dokładnie 1 raz**!
3. **Walka jako deterministyczny *server-side replay*:**
   - Serwer liczy całą walkę (z `seed` i statystykami z DB), atomowo przyznaje nagrody/rating i zwraca kompaktowy **`BattleLog`** (lista rund, ciosów, krytów, uników). Przeglądarka **tylko odtwarza animację** (z zawsze dostępnym przyciskiem **`Skip`**!).
4. **Bezpieczeństwo *via WWW* (klasyczne wektory ataku):**
   - Sesje w ciasteczkach **`HttpOnly; Secure; SameSite=Lax/Strict`** (zero tokenów w `localStorage` pod XSS!), ochrona **CSRF**, nagłówki **CSP**, **SQLi** wyłącznie przez *prepared statements*.
   - **IDOR check:** każdy endpoint sprawdza właściciela zasobu (`WHERE id = $1 AND owner_id = $session_user`), nigdy nie ufaj `playerId` z body!
   - **Audit log ekonomii (append-only):** zapisuj `user_id, delta, balance_after, reason, ref_id, ts` dla każdej zmiany złota i waluty premium.
   - ***Anti-bot* & *multi-account*:** *rate limit* per konto i IP, wykrywanie stałych odstępów kliknięć / transferów między powiązanymi kontami — bez inwazyjnego psucia UX zwykłym graczom.
5. **Mobile-first PWA & „otwarta karta przez 10 godzin”:**
   - Gry *via WWW* żyją na telefonie (`390×844`) i w oknie przeglądarki (`1280×720`) — projektuj responsywny layout od razu z `ui-wireframe-mockup`, `game-ui-designer` (diegetyczne karty/sloty ekwipunku) i `anti-ai-slop-design` (nawigacja/landing/ranking).
   - *Lazy-loading* grafik WebP/AVIF, zero wycieków pamięci/timerów przy długo otwartej karcie, czytelna obsługa utraty połączenia + odświeżenia stanu po `visibilitychange` (powrót do karty!) oraz opcjonalne *Web Push* (wyłącznie *opt-in*!).
6. **SEO, landing & prywatność UE/RODO:**
   - Szybka strona główna (LCP), uczciwy *onboarding* (guest/demo przed ciężką rejestracją — albo błyskawiczne logowanie), polityka prywatności, usuwanie konta (RODO `Right to Erasure`), **bez dark patterns** i z jasną weryfikacją **PEGI 2026** (`compliance-and-rating-officer`).

## Workflow

1. Odbierz pętlę gry i listę zasobów z `async-rpg-loop-and-guilds-designer` (lub `takeover-audit.md` przy przejęciu gry).
2. Napisz ADR stacku *via WWW* w oparciu o startowy schemat [`references/postgres-acid-schema.sql`](references/postgres-acid-schema.sql) (`world_id` pod *sharding/merge*, `economy_ledger`, `idempotency_keys`, `payment_events`).
3. Wybierz model płatności wg [`references/mor-vs-stripe-eu-2026.md`](references/mor-vs-stripe-eu-2026.md) (*MoR* vs *Stripe + VAT OSS* + PL `KSeF` `01.01.2027` + reguły EU CPC `30.09.2026`).
4. Uruchom testy równoległości przez [`scripts/test_race_condition.py`](scripts/test_race_condition.py), auth/mail/E2E/`k6` według [`references/auth-mail-and-e2e.md`](references/auth-mail-and-e2e.md), testy `IDOR`/`CSRF`/`rate limit` oraz przejazd `playtest-visual-reviewer` na **`390×844` i `1280×720`**.
5. Zepnij monitoring błędów, backup bazy danych + test odtworzenia z backupu (`build-and-devops-engineer`). *(Dla aplikacji Android/iOS dołącz `packs/mobile/mobile-store-publishing`.)*

## Check-lista odbioru (DoD)

- [ ] Wszystkie timery, walki, ceny i nagrody liczone wyłącznie na serwerze w **UTC** (*lazy evaluation*).
- [ ] Zaliczony test współbieżności (*race condition*): `10` równoległych żądań nie duplikuje waluty ani przedmiotów.
- [ ] *Append-only* dziennik zmian waluty/przedmiotów + `BattleLog` z działającym przyciskiem `Skip`.
- [ ] Przejście listy bezpieczeństwa web: `HttpOnly`, `CSRF`, `CSP`, *prepared statements*, testy `IDOR`, *rate limits* i usuwanie konta RODO.
- [ ] Zweryfikowany responsywny układ `390×844` oraz `1280×720` + resynchronizacja po powrocie do karty (`visibilitychange`).
