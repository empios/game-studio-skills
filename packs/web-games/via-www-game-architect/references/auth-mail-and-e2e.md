# Auth, Mail Transakcyjny, Playwright E2E i `k6` (*via WWW* / `sfgame`-like)

## 1. Hasła, konta i poczta transakcyjna
- **Hasła:** hashowanie **`Argon2id`** (lub `scrypt` przy braku biblioteki), stałe opóźnienie porównania, *rate limit* na `/login` i `/reset-password` (osobno per IP i per konto!).
- **Sesje:** ciasteczka `HttpOnly; Secure; SameSite=Lax`, rotacja `session_id` po logowaniu i zmianie hasła; **zero JWT w `localStorage`**.
- **Mail transakcyjny (rejestracja / reset / paragon):** skonfiguruj **`SPF` + `DKIM` + `DMARC`** (`p=quarantine` lub `p=reject` po testach!), żeby gracze nie tracili linków aktywacyjnych w spamie; osobna domena/subdomena wysyłkowa (`mail.twojagra.pl`).
- **RODO `Right to Erasure`:** przycisk usunięcia konta anonimizuje `email`, usuwa `password_hash`, kasuje aktywne sesje i zachowuje wyłącznie niezbędne dokumenty księgowe (`payment_events` wymagane podatkowo).

## 2. Starter `Playwright` smoke (`390×844` mobile + `1280×720` desktop)
```js
import { test, expect } from "@playwright/test";

for (const vp of [{ width: 390, height: 844 }, { width: 1280, height: 720 }]) {
  test(`landing & game shell @ ${vp.width}x${vp.height}`, async ({ page }) => {
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    await page.setViewportSize(vp);
    await page.goto(process.env.GAME_URL ?? "http://127.0.0.1:8000");
    await expect(page.locator("main")).toBeVisible();
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    expect(overflow, "horizontal overflow").toBeFalsy();
    expect(errors).toEqual([]);
  });
}
```

## 3. Starter obciążeniowy `k6` (profil `p95` pod misje/ranking)
```js
import http from "k6/http";
import { check } from "k6";

export const options = {
  vus: 50,
  duration: "30s",
  thresholds: { http_req_failed: ["rate<0.01"], http_req_duration: ["p(95)<400"] },
};

export default function () {
  const res = http.get(`${__ENV.GAME_URL || "http://127.0.0.1:8000"}/api/health`);
  check(res, { "status 200": (r) => r.status === 200 });
}
```
