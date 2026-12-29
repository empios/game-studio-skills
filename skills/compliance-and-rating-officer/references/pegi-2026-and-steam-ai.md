# PEGI 2026 & Steamworks AI Disclosure (stan na grudzień 2026 r.)

> To dokumentacja operacyjna studia, **nie** porada prawna. Przed premierą potwierdź aktualne brzmienie formularzy Steamworks i PEGI.

## 1. Progi PEGI po reformie z 12 marca 2026 r.
Nowe kryteria weszły w życie w czerwcu/lipcu 2026 r., a od października 2026 r. PEGI rozszerza je także na już wydane gry cyfrowe.

| Mechanika w grze | Minimalna kategoria PEGI | Uwaga dla naszego studia |
|---|---|---|
| Dzienne zadania / nagrody za powrót (*daily quests*) | **PEGI 7+** | Jeśli gra **karze** za nieobecność (utrata postępu/treści) → **PEGI 12+** |
| Oferty ograniczone czasowo lub ilościowo (FOMO, battle pass) | **PEGI 12+** | Unikać w prostych grach indie dla młodszej publiki |
| Płatne losowe przedmioty (*loot boxes*, **pakiety kart**, gacha) | **PEGI 16+** *(niekiedy 18+)* | **Uwaga na gry karciane!** Jeśli karty kupuje się wyłącznie za walutę zdobywaną w grze (bez realnych pieniędzy), nie jest to *paid random item* |
| Nieograniczona komunikacja bez blokowania/zgłaszania lub NFT/blockchain | **PEGI 18+** | Dotyczy także otwartego czatu/UGC |

## 2. Steamworks AI Generated Content Disclosure (aktualizacja styczeń 2026)
- **Nie wymaga ujawnienia:** narzędzia przyspieszające pracę dewelopera niegenerujące treści widocznych/słyszalnych dla gracza (np. asystenci kodowania).
- **Pre-Generated AI Content (wymaga ujawnienia):** obrazy, tekstury, modele 3D, SFX, muzyka, dialogi lub lokalizacja stworzone przy pomocy AI (np. **Nano Banana**, **ComfyUI**) i dołączone do buildu. W opisie podaj: narzędzie, jakie elementy powstały, oraz realny wkład człowieka (np. *art direction, inpainting, chroma-peel, korekta UI, redakcja `humanizer-polish`*).
- **Live-Generated AI Content (wymaga ujawnienia + guardrails):** treści generowane przez LLM/AI podczas działania gry. Wymaga opisu zabezpieczeń przed nielegalnymi treściami i mechanizmu zgłaszania przez graczy (Valve nie akceptuje live-gen adult sexual content).

## 3. RODO / GDPR i konsument (UE/PL)
- Gry całkowicie offline / lokalne (`localStorage` / plik zapisu bez wysyłki na serwer) mają minimalny ślad RODO.
- Jakakolwiek telemetria, crash reporter, konta, sklep lub analityka wymagają minimalizacji danych, jawnej podstawy prawnej, polityki prywatności i respektowania zakazu *dark patterns* (UE Consumer Law / DSA).
