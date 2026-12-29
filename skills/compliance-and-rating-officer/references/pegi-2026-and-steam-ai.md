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

## 4. Pułapki licencyjne i blokady regionalne modeli AI (stan: 10–12.2026)

| Narzędzie / Model | Ryzyko / ograniczenie | Bezpieczny wybór w studiu |
|---|---|---|
| **`MiniMax H3`** (opcja w `GameAssetStudio`) | **Wykluczenie terytorialne UE / UK / USA / KR** (dotyczy Polski!). | **`Wan 2.2`** (Apache 2.0 na cały świat). |
| **`Apple Depth Pro`** (wagi) | Licencja badawcza `apple-amlr` — brak zgody komercyjnej. | `hypbr synth` (MIT) / `Depth Anything V2 Small` (Apache 2.0). |
| **Recraft / Suno / AIVA / Luma AI / Cascadeur** (free tier) | Brak praw komercyjnych (własność dostawcy, watermark, brak eksportu lub credit). | Płatny plan z archiwum licencji lub lokalne modele Apache 2.0 / MIT (np. `ACE-Step`, `Qwen-Image`, `BiRefNet`, Blender). |
| **Midjourney** | Brak free tier; `> 1 mln USD` przychodu brutto wymaga Pro/Mega. | Nano Banana (wg warunków planu) + lokalne ComfyUI. |

> **Zasada uczciwości Steamworks:** Nigdy nie ukrywaj użycia AI w formularzu Steam (nawet jeśli w sieci krążą porady, by „nie ujawniać i nie wyglądać jak AI”). Eliminuj wizualne *telle* slopu i składaj rzetelne oświadczenie AI.
