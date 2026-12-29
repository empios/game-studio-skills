---
name: blood-engine
description: Pakiet kontekstowy projektu blood-engine (anomalyco/blood 0.0.26, caps: [], freestanding WASM, std.SoA, std.hot, ABI BSL4/RUN4). Instaluj wyłącznie w repozytoriach opartych na blood-engine — nie ładuj globalnie do innych silników.
---
# Engine Pack: `blood-engine` (`anomalyco/blood 0.0.26`)

> Pakiet ładowany **per projekt** — nie jest globalnym skillem studia.

## Przypięty toolchain i składnia
- Kompilator: `blood 0.0.26` z `anomalyco/blood` (pre-alpha). Przed edycją `.blood` przeczytaj `$HOME/.blood/toolchains/v0.0.26/share/skill/SKILL.md` lub uruchom `blood guide`.
- **Pułapki składniowe:** brak `import`/`use`, `'a`, `as`, `/* */`, średników i `::`. `let` jest domyślnie mutowalne (`mut x` / `move x` przy wywołaniu). `.len()` dla `Vec`/`Set`/`Map`/`str`, ale `.len` dla slajców `[T]`.
- Refinement types (`where`) sprawdzane nominalnie — trzymaj na polu lub rozpakuj przez małą funkcję pomocniczą.

## Zasady architektury
- `engine/` i `ui/` (`engine_ui`) muszą pozostać `caps: []` (zero DOM/GPU/FS/sieci/zegara/RNG OS).
- `@derive(std.SoA)` zamyka kolumny `priv std.Vec<F>` w domowym namespace (`engine.events`).
- Stan sesji WASM przechowuj w `std.hot` bez `std.Unsafe`, bufor snapshotu przez `mut dst: [u32]`.
- WASM zwraca `u64` jako **signed `BigInt`** w JS — zawsze owijaj w `BigInt.asUintN(64, ...)`.
- Nie używaj `std.crypto`, `pkg/tls` ani bundlerów/node_modules w `web/`.

## Komendy weryfikacji
```sh
blood check
blood lint
blood test --show-output
blood test --seeds 24
./scripts/build-wasm.sh && ./scripts/build-wasm-hs.sh && ./scripts/build-wasm-runner.sh
node web/smoke.mjs && node web/smoke-hs.mjs && node web/smoke-runner.mjs
```
