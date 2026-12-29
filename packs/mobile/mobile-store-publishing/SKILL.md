---
name: mobile-store-publishing
description: "Pakiet dystrybucji mobilnej (Google Play & Apple App Store, w tym wrappery web->mobile Capacitor/TWA dla gier via WWW): Android App Bundle API 36, wymóg 12 testerów x 14 dni (Google Play), Data safety, usuwanie konta in-app + URL, Apple $99/rok, Sign in with Apple, ATT oraz zasady UE DMA."
---
# Mobile Store Publishing (Google Play / App Store / Web→Mobile)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/mobile` — Publikacja Mobilna & Wrappery *Web→Mobile* |
| **Handoff IN** | Działający build mobilny lub responsywne PWA (`via-www-game-architect`), `release/compliance-dossier.md`, kapsuły/ikony (`marketing-and-capsule-artist`) |
| **Handoff OUT** | Lista kontrolna `Play Console / App Store Connect`, manifest uprawnień, *Data safety / Privacy Nutrition Labels*, testowy build `.aab` / `.ipa` |
| **Bramka / DoD** | Bramka **G6 (mobile)**: zgodność `API 36`, przejście `12×14` (dla nowych kont osobistych Play), działające usuwanie konta in-app + URL, `0` blokerów reviewerów |
| **Nie robi** | Nie buduje backendu gry (`via-www-game-architect`) ani certyfikacji konsol (`packs/aaa/console-porting-and-cert-qa`) |

## Twarde reguły (`2026`)

1. **Google Play (`$25` jednorazowo):**
   - Nowe zgłoszenia wymagają **Android App Bundle (`.aab`) z `targetSdk = API 36`** (weryfikuj przed wydaniem w Play Console).
   - **Bramka `12 × 14` (konta osobiste utworzone po `13.11.2023`):** minimum **`12` aktywnie zapisanych testerów przez `14` ciągłych dni** w teście zamkniętym przed wnioskiem o produkcję!
   - **Obowiązkowe deklaracje:** *Data safety*, deklaracje **assetów AI**, kategoria wiekowa, instrukcje logowania dla reviewera (konto testowe bez 2FA!) oraz **usuwanie konta w aplikacji i pod publicznym adresem URL** (zbieżne z RODO!).
2. **Apple App Store (`$99/rok`, D-U-N-S dla firm):**
   - Jeśli oferujesz logowanie Google/Discord/Facebook, dodaj równorzędne ***Sign in with Apple*** (inaczej odrzucenie!).
   - Jeśli śledzisz urządzenia reklamowo — obowiązkowy monit **ATT**; *Privacy Nutrition Labels* muszą odpowiadać realnej telemetrii (`telemetry-and-postlaunch-analyst`).
   - **UE DMA (`App Store` w UE):** sprawdź aktualne warunki dystrybucji alternatywnej i *web store* w `developer.apple.com/support/apps-in-the-eu/`.
3. **Pułapki wrapperów *web → mobile* (`Capacitor` / `TWA` / `WebView`):**
   - *Safe-area insets* (`viewport-fit=cover`, notch, dolny pasek gestów!), *pull-to-refresh* wyłączony wewnątrz gry, *deep links* dla logowania OAuth i płatności oraz czytelny ekran utraty sieci.
   - Nie wrzucaj pustego linku do strony jako „aplikacji” — Apple odrzuca *thin WebView wrappers* (zapewnij natywne *push opt-in*, ikony, cache i pełny UX mobile!).
   - Weryfikuj reguły prowizji sklepowej (`IAP` vs linki zewnętrzne w UE/USA) przed wpięciem płatności `MoR` z przeglądarki.

## Workflow

1. Załóż i zweryfikuj konta `Google Play` / `Apple Developer` (wcześniej — weryfikacja D-U-N-S i `12×14` zajmują tygodnie!).
2. Przygotuj `.aab` (`API 36`) / `.ipa`, konta testowe dla reviewerów, politykę prywatności, URL usuwania konta i ikony/screeny (`marketing-and-capsule-artist`).
3. Przeprowadź test *safe-area*, *offline*, *background/resume*, powiadomień *opt-in* i przepływu zakupów.
4. Przekaż deklaracje do `compliance-and-rating-officer` i wyślij na test zamknięty przed premierą.

## Check-lista odbioru (DoD)

- [ ] `.aab` spełnia `API 36` (+ zaplanowane `12×14` dla kont osobistych Play); przygotowane konto reviewera bez 2FA.
- [ ] Działające **usuwanie konta w aplikacji i przez URL**, aktualne *Data safety / Privacy Labels* i deklaracje AI.
- [ ] *Safe-area*, *Sign in with Apple* (jeśli jest OAuth), *offline fallback* i zasady płatności zweryfikowane przed wysłaniem.
