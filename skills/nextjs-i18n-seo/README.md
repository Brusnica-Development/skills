# Next.js i18n SEO

Sets up or audits multilingual SEO in Next.js App Router with `next-intl`: default locale at the root (`localePrefix: "as-needed"`), reciprocal `hreflang` + `x-default` in both HTML and `sitemap.xml`, bot-safe `Accept-Language` redirects that never deindex your root locale, and redirect-free `og:image` URLs.

## Use

Ask Claude, in your Next.js project:

- "Audit our next-intl SEO, hreflang and middleware redirects"
- "Set up bot-safe language redirect and multilingual sitemap.xml"
- «Проверь мультиязычное SEO, hreflang и редиректы в Next.js»

## Needs

- A Next.js App Router project (built for `next-intl`, adaptable to other i18n routers).
- `curl` to verify live or local production responses.

## Limits

- Redirect rules in `middleware.ts` do not override edge rules in Cloudflare or nginx — check CDN caching separately.
- Changing the default locale on an already-indexed site requires permanent 301 redirects and Search Console monitoring.

Pair with the free [Meta tags & OG generator](https://brusnica.dev/en/tools/meta-tags-generator) and [GEO audit skill](https://brusnica.dev/en/skills/geo-audit).
