# CSP for analytics & widgets

Configures and debugs `Content-Security-Policy` for sites running Umami Cloud, Meta Pixel, GA4, Plausible or third-party chat widgets — wiring allowed origins from the same modules that render the tags, catching silent split-host beacon blocks and duplicate nginx headers, and verifying real ingest requests in headless Chrome.

## Use

Ask Claude, in your project:

- "Add strict CSP without breaking Umami and Meta Pixel"
- "Our analytics script loads but dashboard shows zero visits — check CSP"
- «Настрой CSP для аналитики и виджетов и проверь, что события доходят»

## Needs

- A web codebase (Next.js, Astro, Express, nginx, etc.).
- `curl` plus Chrome/Chromium or Playwright to verify outbound beacons.

## Limits

- Completely static (SSG) sites in Next.js require `'unsafe-inline'` in `script-src` for hydration; removing it requires per-request nonces via SSR/middleware.

Audit your site's crawler access alongside CSP with the free [GEO audit skill](https://brusnica.dev/en/skills/geo-audit).
