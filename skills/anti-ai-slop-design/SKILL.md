---
name: anti-ai-slop-design
description: Eliminuje generyczny AI-slop w interfejsach webowych i warstwie chrome gier (launchery jak hub.html, strony gier, press-kit, panele dev, ustawienia systemowe), wymuszając hierarchię 1-do-3, typografię, elevation, fizykę ruchu i bramkę 7 osi. Dla diegetycznego HUD-u i kart wewnątrz samej gry używaj game-ui-designer. Nie tworzy makiet wstępnych (ui-wireframe-mockup).
---
# Anti-AI-Slop Design (UI Craft & Chrome Auditor)

| Pole | Wartość |
|---|---|
| **Dział / Rola** | 6. UI, UX i Dostępność — UI Craft & Chrome Auditor |
| **Handoff IN** | Zatwierdzone makiety lub istniejący kod portalu, launchera, strony marketingowej, ustawień |
| **Handoff OUT** | Dopracowany interfejs *chrome* + ocena **7 osi** (cel `>= 4/5` na każdej) ze zrzutów `1280×720` |
| **Bramka / DoD** | Zero 12 antywzorców AI-slop, `>= 4/5` w każdej z 7 osi, `>= 4.5:1` kontrast, 0 błędów konsoli |
| **Nie robi** | Nie usuwa celowej, oszczędnej diegetyki wewnątrz HUD-u gry (`game-ui-designer`) |

> **Kontrakt arbitrażowy z `game-ui-designer`:** Ten skill rządzi warstwą **chrome** (portale, launchery, landing page, press-kit, menu systemowe, narzędzia dev). Wewnątrz rozgrywki (HUD, karty, minimapa, `Godot Control`, `UE5 CommonUI`, Canvas) pierwszeństwo ma `game-ui-designer` — zasady kontrastu, hierarchii, ruchu i braku badge vomit nadal obowiązują.

## 1. Dwanaście twardych odrzuceń (AI-Slop Tells)

1. **Więzienie box-in-box:** Nie owijaj każdego widgetu grubą jasną ramką — używaj przesunięcia tonalnego i wspólnych linii `1px` (`rgba(255,255,255,0.07)` w trybie ciemnym).
2. **Krzyczące pigułki eyebrow:** Usuń wersalikowe etykiety (`OVERVIEW`, `SYSTEM ONLINE`) nad każdym nagłówkiem.
3. **Wymiociny z badge'y i kolorów:** Jedno neutralne tło + **1 chirurgiczny akcent** (`<= 10%` ekranu); kolory semantyczne wyłącznie dla realnego stanu.
4. **Fioletowo-indygo plamy AI:** Zero rozmytych `#6366f1` narożników i gradientowych nagłówków.
5. **Monospace / ALL-CAPS wszędzie:** Neo-grotesk (`Inter`/`Geist`/`Saira`/system-ui) do UI i treści; monospace (`tabular-nums`) wyłącznie do liczb, ID, kodu i `<kbd>`.
6. **Emoji jako ikony UI:** Wyłącznie spójne ikony SVG o jednej grubości linii (`1.5–1.75px`).
7. **Dekoracyjna taśma ostrzegawcza i ciężkie nity w *chrome*:** Niedopuszczalne w portalach/launcherach/standardowych układach webowych (opt-in wyłącznie w diegetycznym HUD-zie `game-ui-designer`).
8. **Kopiowana symetria:** Zamiast `hero → 2 CTA → 3 identyczne karty`, użyj asymetrii, wierszy ledgerowych, bento lub realnego podglądu gry.
9. **Zmyślone metryki:** Zero fałszywych `+99.9% Uptime` albo `10x Faster`.
10. **Duplikaty KPI i filtry na każdej karcie:** Jedno źródło prawdy; przełącznik motywu/filtru raz na poziomie strony.
11. **Brak stanów interaktywnych:** Każdy przycisk, tab, input i slot ma *default, hover, focus-visible, active, disabled, selected*.
12. **Powolne `ease-in`:** Nigdy `400ms ease-in`.

## 2. System *Quiet Precision Dark* & typografia

- **Warstwy:** canvas `#09090b` + delikatny *top skylight* → panel `#111113` → elevated `#18181b` + `inset 0 1px 0 rgba(255,255,255,0.06)`.
- **Główne CTA:** odwrócony wysoki kontrast (`#fafafa` bg / `#09090b` ink na ciemnym). Jeden akcent marki (`<= 10%`).
- **Max 2 rodziny fontów** (plus opcjonalny font display tylko dla tytułu gry). Display tracking `-0.025em..-0.035em`, body `14–16px`, `line-height 1.55`, `<= 72ch`.
- **Siatka `4px/8px`** i zagnieżdżone promienie: `R_inner = max(0, R_outer - padding)`.

## 3. Fizyka ruchu (Emil Kowalski Rules)

- Częste akcje (100+/dzień): `0ms`.
- Mikro-interakcje (hover, toggle, tab, toast): `120–170ms` z `cubic-bezier(0.23, 1, 0.32, 1)`.
- Kliknięcie: `:active:not(:disabled) { transform: scale(0.97); }`.
- Respektuj `@media (prefers-reduced-motion: no-preference)`.

## 4. Check-lista odbioru — Bramka 7 osi (`>= 4/5` każda)

Na prawdziwych zrzutach ekranu `1280×720` (oraz mobile, jeśli dotyczy) oceń:
1. **Czystość anty-slop** (zero eyebrow, badge vomit, box-in-box, fioletowych plam)
2. **Hierarchia i reguła 1-do-3** (1 dominujący fokus, maks. 3 ciche akcje)
3. **Dyscyplina typograficzna** (grotesk + tabular mono, tight display, `<= 72ch`)
4. **Spacing i matematyka promieni** (rytm 4/8px, oddech, cienkie podziały)
5. **Rzemiosło powierzchni** (subtelne elevation, specular top edge, 1 akcent)
6. **Ruch i 8 stanów kontrolek** (`<= 170ms` ease-out, `:active`, `:focus-visible`)
7. **Dostępność i integralność** (`>= 4.5:1`, semantyczny HTML, natywny `<dialog>`, `0` błędów konsoli/obrazów)

Jeśli jakakolwiek oś ma `< 4/5`, napraw największe wady i powtórz zrzut przed odbiorem.
