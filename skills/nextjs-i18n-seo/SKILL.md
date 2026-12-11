---
name: nextjs-i18n-seo
description: Next.js App Router + next-intl SEO setup — default locale at root (as-needed), reciprocal hreflang with x-default, multilingual sitemap.xml, bot-safe geo/language redirect without deindexing, and redirect-free og:image. Use when setting up or auditing multilingual Next.js SEO, next-intl middleware redirects, hreflang mismatches, or «мультиязычное SEO в Next.js».
---

# nextjs-i18n-seo

Multilingual Next.js sites quietly lose half their search traffic to four mistakes: redirecting bots by `Accept-Language`, omitting `x-default` from `sitemap.xml`, letting `og:image` 307-redirect under `localePrefix: "as-needed"`, and forgetting `Vary`/`Cache-Control` on language redirects. Your job is to wire all four cleanly and verify every URL with `curl`.

## 1. Routing & URL contract

Use `localePrefix: "as-needed"` when the primary locale lives at `/` and secondary locales live under `/<locale>` (for example `/` for `en` or `ru`, `/de` or `/en` for the second language).

- Keep one helper `localizedUrl(locale, path)` that mirrors `routing.localePrefix` and feed it to **every** SEO surface: `<link rel="canonical">`, `hreflang` alternates, `og:url`, `og:image`, and `sitemap.ts`.
- Disable `next-intl`'s built-in `localeDetection` when you want custom bot-safe language routing; otherwise its redirect fires for crawlers too.
- Never hardcode `/${locale}/opengraph-image`: for the default locale under `as-needed`, `/<default>/opengraph-image` returns a `307` to `/opengraph-image`, which breaks previews in Telegram, LinkedIn and X. Always pass `localizedUrl(locale, "/opengraph-image")`.

## 2. Bot-safe language redirect

In `src/middleware.ts`, redirect on `Accept-Language` **only** when all five conditions hold:

1. `request.method === "GET"`
2. The URL has no explicit locale prefix
3. No `NEXT_LOCALE` cookie is set (first visit only; manual switches must stick)
4. `User-Agent` does **not** match crawlers, preview bots, AI fetchers, or speed auditors (`Googlebot`, `GoogleOther`, `Google-InspectionTool`, `Chrome-Lighthouse`, `PageSpeed`, `Yandex`, `BingPreview`, `LinkedInBot`, `Twitterbot`, `TelegramBot`, `ChatGPT-User`, `OAI-SearchBot`, `Claude-User`, `Perplexity-User`, `Meta-ExternalAgent`)
5. Primary language from `Accept-Language` maps to a non-default locale

On every redirect response set:
- `Vary: Accept-Language, Cookie`
- `Cache-Control: private, no-store`

Without those two headers, a CDN or nginx microcache can cache the `307` and redirect search bots and default-locale visitors to the wrong language. Full checklist and regex in [references/pitfalls.md](references/pitfalls.md).

## 3. Metadata, hreflang and sitemap

- Emit `canonical`, all locale `languages`, and `"x-default"` in both `pageMetadata()` (HTML `<link rel="alternate">`) **and** `src/app/sitemap.ts` (`alternates.languages`). Mismatches between HTML hreflang and sitemap trigger Search Console errors.
- Emit `openGraph.url`, `openGraph.locale`, and `openGraph.alternateLocale` on every page; Next.js replaces `openGraph`/`twitter` wholesale instead of merging with `layout.tsx`, so centralize them in one helper.
- Do not stamp `lastModified: new Date()` on every page in `sitemap.ts`: updating every `lastmod` on every deploy teaches Google to ignore your `lastmod` values. Track real content dates per page or per release.

## 4. Verify

Build and run `next start`, then check:

1. `curl -sSI -A "Chrome-Lighthouse" -H "Accept-Language: en-US" "$ORIGIN/"` → `200`, no redirect.
2. `curl -sSI -A "OAI-SearchBot" -H "Accept-Language: en-US" "$ORIGIN/"` → `200`, no redirect.
3. `curl -sSI -A "Mozilla/5.0" -H "Accept-Language: en-US" "$ORIGIN/"` → `307` with `Vary: Accept-Language, Cookie` and `Cache-Control: private, no-store`.
4. `og:image` URL from the default-locale HTML returns `200` directly (no `307`).
5. `sitemap.xml` includes `hreflang="x-default"` and reciprocal alternates for every URL.

Done when all five checks pass against the built app.
