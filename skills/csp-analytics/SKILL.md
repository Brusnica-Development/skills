---
name: csp-analytics
description: Content-Security-Policy for sites with analytics, ad pixels and chat widgets (Umami, Meta Pixel, GA4, Plausible, custom widgets) where loader and ingest live on different hosts. Prevents silent beacon drops, catches duplicate nginx/framework headers, and verifies events with headless Chrome net-log. Use when setting up or debugging CSP blocking Umami, Meta Pixel, GA4 or chat widgets, or «CSP блокирует аналитику».
---

# csp-analytics

Strict CSP often kills analytics **silently**: the loader script downloads with `200`, the dashboard stays at zero, and nobody notices for weeks because the page looks fine. The root cause is almost always split origins (script host ≠ event ingest host) or a directive people forget (`frame-src` and `form-action` for Meta Pixel 2.9.x). Your job is to derive CSP origins from the same modules that render the tags and verify every outbound beacon in a real browser.

## 1. Single source of truth

Never hand-edit hostnames in `next.config.ts` or nginx separately from the `<script>` tag.

- Put each third-party integration in its own small module (`lib/analytics.ts`, `lib/pixel.ts`, `lib/widget.ts`) that exports both the tag URL/ID and helper functions returning the exact CSP origins (`scriptOrigin()`, `connectOrigins()`, `trackOrigin()`).
- Import those helpers directly in `next.config.ts` (or your header builder) so changing a URL or disabling a tracker via env automatically updates the CSP.
- Set `poweredByHeader: false` in Next.js and make sure reverse proxies (nginx, CloudPanel, Cloudflare) do **not** emit duplicate conflicting headers (`X-Frame-Options: DENY` + `SAMEORIGIN`, or two `Referrer-Policy` headers).

## 2. Split-host matrix

Consult [references/hosts.md](references/hosts.md) for exact directives per provider. The two traps that silently drop 100% of events:

- **Umami Cloud:** `script.js` is served from `https://cloud.umami.is`, but beacons POST to `https://gateway.umami.is/api/send`. Allowing only `cloud.umami.is` in `connect-src` kills every pageview silently.
- **Meta Pixel (`fbevents.js` 2.9.x):** loader comes from `https://connect.facebook.net`, while events POST via a hidden `<form>` into a hidden `<iframe>` at `https://www.facebook.com/tr/`. Without `https://www.facebook.com` in **`frame-src` and `form-action`** (in addition to `img-src` and `connect-src`), the script loads fine and every `PageView`/`Lead` is blocked.
- **Chat widgets:** check whether the loader, public API (`/api/public/...`), and avatar images share one origin or split across a CDN. Add the origin to `script-src`, `connect-src`, and `img-src` (and `frame-src` if it mounts an iframe).

## 3. Verify with real network traffic

Checking `curl -I` only proves the header exists — it does **not** prove beacons get through.

1. Inspect response headers on the live URL (`curl -sSI "$ORIGIN/"`) and confirm zero duplicate security headers (`Content-Security-Policy`, `X-Frame-Options`, `Referrer-Policy`, `X-Content-Type-Options`).
2. Open the page in headless Chrome / Playwright, capture console CSP violations (must be `0`), and assert `200`/`204` on the actual ingest requests (`POST gateway.umami.is/api/send`, `POST www.facebook.com/tr/`, widget API fetch). Commands are in [references/hosts.md](references/hosts.md).

Done when CSP is wired to integration modules, zero duplicate headers exist, console has zero CSP errors, and every enabled tracker's ingest request succeeds.
