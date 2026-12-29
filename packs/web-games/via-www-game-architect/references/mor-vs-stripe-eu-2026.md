# Płatności *via WWW*: Merchant of Record (MoR) vs Stripe + UE/PL (`12.2026`)

> Skrót operacyjny (zweryfikowany `29.12.2026`). Przed uruchomieniem realnych płatności potwierdź aktualne tabele prowizji i regulamin z księgowym oraz prawnikiem.

## 1. Kiedy MoR, a kiedy zwykły procesor (`Stripe`)?

| Model | Kto jest prawnie sprzedawcą? | VAT OSS / podatki zagraniczne | Chargebacki i oszustwa | Typowe stawki referencyjne (`11.2026`) |
|---|---|---|---|---|
| **Merchant of Record** (`Paddle`, `Lemon Squeezy`, `Polar Starter`, `tiun`) | Operator MoR (Ty wystawiasz jedną fakturę B2B na MoR!) | **Po stronie MoR** (27 krajów UE + świat) | **Przejmuje MoR** (zazwyczaj w cenie) | `~5% + $0.50` (`Paddle` / `Lemon Squeezy` / `Polar`); `tiun`: `2.9% + $0.30` (+ `1.5%` wypłata, min. `$200`) |
| **Procesor płatności** (`Stripe` bez MoR) | **Ty / Twoja firma** | **Po Twojej stronie** (`VAT OSS` B2C UE + `Stripe Tax Complete` od `$90/mies.` za 2 rejestracje) | **Po Twojej stronie** (opłaty sporne + ryzyko) | Niższa prowizja bazowa, ale dochodzi koszt obsługi VAT, faktur i sporów |
| **Hybryda** (`Stripe Managed Payments`) | Stripe jako MoR | Po stronie Stripe | Obsługiwane przez Stripe | `+3.5%` ponad standardowe stawki Stripe |

*Uwaga na koszty ukryte:* przed wyborem sprawdź dopłaty za **PayPal**, karty zagraniczne, przewalutowanie (`FX`), wypłatę (`payout`) oraz politykę akceptacji *gier i walut wirtualnych* (nie każdy MoR akceptuje wirtualne waluty lub losowe skrzynki!).

## 2. Zasady dla Polski i UE (2026–2027)
1. **`KSeF` od `01.01.2027`:** zwolnienia przejściowe w PL (`<= 10 000 PLN` brutto/mies. i faktury z kas) kończą się `31.12.2026` — zaplanuj integrację fakturowania z księgowością.
2. **EU CPC (`30.09.2026`):** wyświetlaj ceny pakietów waluty wirtualnej **zawsze w prawdziwej walucie (`PLN`/`EUR`)** obok ilości waluty w grze; bez fałszywych liczników FOMO.
3. **14-dniowe odstąpienie:** nie zakładaj automatycznie, że standardowy checkbox zwalnia z prawa odstąpienia przy zakupie samej *waluty wirtualnej* — zweryfikuj regulamin z prawnikiem i zapisuj `eu_withdrawal_notice_ack` w `payment_events`.
4. **Idempotentny webhook:** waliduj podpis kryptograficzny webhooka dostawcy i zapisuj `provider_event_id` jako `PRIMARY KEY`, zanim dopiszesz `premium_currency` w jednej transakcji z `economy_ledger`.
