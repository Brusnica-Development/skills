# Next.js i18n SEO pitfalls & verification recipes

## Bot regex (middleware.ts)

Tokens that do **not** contain the word `bot` — these are the ones most custom regexes miss:

```ts
export const BOT_RE =
  /bot|crawler|spider|slurp|yandex|bingpreview|petalsearch|duckduckgo|whatsapp|facebookexternalhit|linkedinbot|vkshare|viber|googleother|google-inspectiontool|chrome-lighthouse|pagespeed|ptst|chatgpt|claude|perplexity|anthropic|mistralai|cohere-ai|diffbot|google-extended|meta-externalagent|meta-externalfetcher/i;
```

Watch out for typos like `linkedininbot` — test each critical UA with `curl` after editing.

## Common failure modes

1. **PageSpeed / Lighthouse measures the wrong locale.** PageSpeed Insights sends `Accept-Language: en-US`. Without `chrome-lighthouse` / `pagespeed` in `BOT_RE`, checking `/` redirects to `/en`, adding a full redirect RTT to LCP and auditing the wrong page.
2. **CDN caches a 307 redirect.** If nginx or Cloudflare caches a response that lacks `Vary: Accept-Language, Cookie` and `Cache-Control: private, no-store`, one foreign visit can poison the root `/` for every user and crawler.
3. **`/ru/opengraph-image` returns 307.** Under `localePrefix: "as-needed"`, `next-intl` redirects prefixed default-locale paths to the root. Always compute `og:image` via `localizedUrl(locale, "/opengraph-image")`, never `` `${siteUrl}/${locale}/opengraph-image` ``.
4. **Missing `x-default` in `sitemap.ts`.** Next.js `MetadataRoute.Sitemap` supports `"x-default"` inside `alternates.languages`:
   ```ts
   alternates: {
     languages: {
       ru: localizedUrl("ru", path),
       en: localizedUrl("en", path),
       "x-default": localizedUrl("ru", path),
     },
   }
   ```
5. **Next.js shallow-merges `openGraph`.** Declaring `openGraph` on a page drops `images`, `siteName` and `type` from `layout.tsx`. Put every page's metadata through a single `pageMetadata()` helper.

## Verification commands

```bash
ORIGIN="http://127.0.0.1:3000"

# 1. Bots and Lighthouse stay on 200
for ua in "Googlebot" "Google-InspectionTool" "Chrome-Lighthouse" "LinkedInBot/1.0" "OAI-SearchBot" "Claude-User"; do
  printf '%-24s ' "$ua"
  curl -sS -o /dev/null -A "$ua" -H "Accept-Language: en-US" -w '%{http_code} -> %{redirect_url}\n' "$ORIGIN/"
done

# 2. Regular browser with non-default Accept-Language redirects with safe headers
curl -sSI -A "Mozilla/5.0" -H "Accept-Language: en-US,en;q=0.9" "$ORIGIN/" \
  | grep -iE '^(HTTP/|location:|vary:|cache-control:|set-cookie:)'

# 3. og:image returns 200 directly
OG=$(curl -sS -H "Accept-Language: ru-RU" "$ORIGIN/" | grep -oE 'property="og:image" content="[^"]+"' | head -1 | cut -d'"' -f4)
echo "og:image = $OG"
curl -sSI "$OG" | head -n 3
```
