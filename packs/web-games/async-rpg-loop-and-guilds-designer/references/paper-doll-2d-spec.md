# Specyfikacja modularnego *Paper-Doll* 2D (gry *via WWW* / `sfgame`-like)

> Zamiast generować tysiące kombinacji `rasa × klasa × zbroja × broń` w ComfyUI, buduj postać z **niezależnych warstw na wspólnym płótnie i stałych punktach kotwiczenia**.

## 1. Siatka bazowa i kotwice
- **Wspólne płótno logiczne:** np. `512×512` (eksport `WebP` lossless/wysokie Q z kanałem alfa + mniejsza kopia `@0.5x` pod listę rankingową / miniaturę!).
- **Stałe punkty (`anchors.json`):** `pelvis`, `neck`, `head_top`, `shoulder_l/r`, `hand_main`, `hand_off`, `mount_saddle` — **każdy przedmiot z danego slotu** musi pasować na te same piksele!
- **Jedno źródło obrysu:** wszystkie warstwy rysują ten sam *outline* (`art-bible.md` — `one surface language`), brak mieszania grubości kreski między hełmem a tarczą!

## 2. Kolejność warstw (`Z-index`, od tyłu do przodu)
| `Z` | Warstwa | Uwagi / maskowanie |
|---:|---|---|
| 10 | `bg_portrait` | Ramka / tło klasy lub biomu |
| 20 | `mount_back` | Tylne ciało / siodło wierzchowca |
| 30 | `cape_back` | Peleryna / skrzydła za sylwetką |
| 40 | `hair_back` | Ukryj, gdy `helmet.flags.hide_hair_back == true` |
| 50 | `body_base` | Rasa + płeć / sylwetka |
| 60 | `face_eyes_mouth` | Zestaw wyrazów twarzy (neutral / hurt / victory) |
| 70 | `boots_legs` | Buty i nagolenniki |
| 80 | `chest_armor` | Pancerz / szata |
| 90 | `belt` | Pas (zawsze nad łączeniem `chest` i `legs`!) |
| 100 | `gloves` | Rękawice zasłaniające mankiet rękawa |
| 110 | `weapon_offhand` | Tarcza / księga / sztylet |
| 120 | `hair_front` | Ukryj przy pełnym hełmie (`hide_hair_front`) |
| 130 | `helmet_front` | Hełm / kaptur / korona |
| 140 | `weapon_main` | Broń główna w dłoni (`hand_main`) |
| 150 | `rarity_tint_fx` | Subtelna ramka / *emissive rim* (bez zasłaniania twarzy!) |
| 160 | `mount_front` | Przedni łeb/uprząż (jeśli wystaje przed nogi) |

## 3. Budżet plików i anty-slop
- Dla wariantów kolorystycznych i rzadkości (`common → legendary`) używaj **masek barwienia (*tint mask*)** i ramek slotów zamiast mnożenia 5 kopii tego samego PNG.
- Wszystkie warstwy przepuszczaj przez `sprite_tools.py` / `audit_provenance.py` i testuj wizualnie `5` skrajnych zestawów (największy hełm + peleryna + ogromny młot + wierzchowiec) w `playtest-visual-reviewer` na **`390×844` i `1280×720`**.
