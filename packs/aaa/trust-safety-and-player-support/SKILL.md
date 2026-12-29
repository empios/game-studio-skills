---
name: trust-safety-and-player-support
description: "Moduł AAA — Trust & Safety, Moderation & Player Support Lead: projektuje kolejkę zgłoszeń graczy, procesy eskalacji naruszeń, filtry toksyczności, ochronę nieletnich (DSA/PEGI) oraz SLA i szablony wsparcia klienta dla gier społecznościowych i UGC."
---
# Trust & Safety, Moderation & Player Support (Moduł AAA)

| Pole | Wartość |
|---|---|
| **Moduł / Dział** | `packs/aaa` — Bezpieczeństwo Społeczności, Moderacja & Support |
| **Handoff IN** | Zasady `report/block/mute` z `anti-cheat-and-net-security`, wymagania prawne `compliance-and-rating-officer`, kanały `community-pr-and-creator-manager` |
| **Handoff OUT** | Kodeks postępowania (*Code of Conduct* po humanizerach PL/EN!), macierz eskalacji i kar, *SLA* supportu, szablony odpowiedzi |
| **Bramka / DoD** | Bramka **G6 (społeczności/UGC)**: działająca ścieżka odwołań, procedura treści nielegalnych/ochrony nieletnich, jasne *SLA* i brak nieuzasadnionych banów |
| **Nie robi** | Nie projektuje zabezpieczeń pakietów/anti-cheat (`anti-cheat-and-net-security`) ani kampanii PR (`community-pr-and-creator-manager`) |

## Twarde reguły

1. **Człowiek podejmuje trudne decyzje:** Automatyczne filtry służą do kolejkowania i blokowania oczywistego spamu — stały ban, zawieszenie płatnego konta i sprawy ochrony nieletnich wymagają weryfikacji człowieka oraz ścieżki **odwołania (*appeal*)**.
2. **Jasna macierz eskalacji i *SLA*:** Ustal konkretne progi czasu reakcji (np. zagrożenie życia / CSAM / treści nielegalne — natychmiast; *harassment* — `< 24 h`; problemy z zakupami/zapisem — `< 48 h`) i jawne szczeble kar (ostrzeżenie → *mute* → czasowy ban → perm ban).
3. **Ochrona nieletnich i DSA UE:** Utrzymuj przejrzysty regulamin, łatwy przycisk zgłoszenia w grze i poza nią oraz logi uzasadnień decyzji moderacyjnych (bez nadmiarowego gromadzenia PII!).
4. **Spójny, empatyczny ton wsparcia:** Szablony odpowiedzi supportu nie brzmią jak bot — przepuść je przez `polish-editor-humanizer` (PL) i `english-editor-humanizer` (EN).

## Workflow

1. Opracuj krótki, zrozumiały *Code of Conduct* (po humanizerach PL/EN) i podlinkuj go w grze oraz na Discordzie.
2. Zaprojektuj kolejkę ticketów (`bug / billing / appeal / abuse / urgent safety`) wraz z uprawnieniami RBAC (kto widzi jakie dane).
3. Przećwicz 3 scenariusze kryzysowe (*raid* na czat, fałszywy *mass-report*, utrata zakupów po awarii serwera).
4. Zestawiaj miesięczne metryki czasu odpowiedzi i najczęstszych zgłoszeń dla `studio-producer` i `community-pr-and-creator-manager`.

## Check-lista odbioru (DoD)

- [ ] Istnieje jasny *Code of Conduct*, macierz kar oraz dwustronna ścieżka odwołania (*appeal*).
- [ ] Zdefiniowano progi *SLA* dla spraw bezpieczeństwa/nieletnich, nadużyć, zakupów i błędów.
- [ ] Szablony odpowiedzi przeszły redakcję PL/EN (`humanizer`) i respektują minimalizację danych RODO.
