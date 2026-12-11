---
name: llms-txt-nextjs
description: Build-time /llms.txt route for Next.js App Router generated directly from the site's content and config so it never drifts out of date. Follows llmstxt.org, supports multilingual sites, sets proper headers and verifies every link returns 200. Use when adding or fixing llms.txt in Next.js or «сделать llms.txt в Next.js».
---

# llms-txt-nextjs

A hand-written `public/llms.txt` goes stale the first time you change prices, rename a service or launch a new page. In Next.js App Router, generate `/llms.txt` at build time from the exact same data modules (`messages/*.json`, `site.ts`, product catalog) that render the site.

## 1. Route placement and caching

- Place the route at `src/app/llms.txt/route.ts` — outside `[locale]/`, so it lives at `/llms.txt`.
- Confirm `middleware.ts` matcher skips dotted paths (`.*\\..*`); otherwise i18n middleware intercepts `/llms.txt` and redirects or 404s it.
- Export `export const dynamic = "force-static";` so the file is rendered once at build time with zero runtime cost.
- Return `Content-Type: text/plain; charset=utf-8` and `Cache-Control: public, max-age=3600, s-maxage=86400`.

## 2. Structure (llmstxt.org)

Follow the spec in [references/spec.md](references/spec.md):

1. `# Brand Name` — single H1.
2. `> One-to-two sentence factual summary` — who you are, what you build/sell, where you operate, canonical URL. No slogans.
3. Short disambiguation paragraph if the brand name collides with another entity or has alternate spellings.
4. `##` sections with `- [Title](https://absolute-url): one-line factual description` links:
   - Contacts, legal entity / key facts, stack
   - Services / products (generated from your slug list, not hardcoded)
   - Pricing (respecting feature flags and promo expiry at build time)
   - Case studies / docs / free tools
   - FAQ (directly from your visible FAQ array)
5. On multilingual sites, include an `## English overview` section (or link to `/llms-en.txt`) so English-language AI queries receive English descriptions and `/en/*` URLs.
6. Put low-priority links last under `## Optional` (per llmstxt.org, agents drop `Optional` first when truncating context).

## 3. Verify

Build, start locally, and run three checks:

1. `curl -sSI "$ORIGIN/llms.txt"` returns `200`, `text/plain; charset=utf-8`, and `Cache-Control`.
2. Every `https://...` URL inside `/llms.txt` (for the site's own origin) returns `200`, not `307` or `404`.
3. Total size stays concise (typically 3–12 KB / ~1,000–3,000 tokens) so AI fetchers do not truncate the middle.

Done when `/llms.txt` builds statically from source data, every internal link returns `200`, and no hardcoded copy duplicates page strings.
