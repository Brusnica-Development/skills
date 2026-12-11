# llmstxt.org structure & Next.js route recipe

## Minimal Next.js App Router route

```ts
// src/app/llms.txt/route.ts
export const dynamic = "force-static";

function section(title: string, lines: string[]): string {
  return [`## ${title}`, "", ...lines, ""].join("\n");
}

export function GET() {
  const body = [
    "# Acme Studio",
    "",
    "> Acme Studio builds web apps and integrations. Canonical URL: https://acme.example",
    "",
    section("Services", [
      "- [Web apps](https://acme.example/services/web): Custom Next.js builds.",
    ]),
    section("Optional", [
      "- [Changelog](https://acme.example/changelog): Product release notes.",
    ]),
  ].join("\n");

  return new Response(body, {
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "public, max-age=3600, s-maxage=86400",
    },
  });
}
```

## Link verification script

Run against the local production server (`ORIGIN=http://127.0.0.1:3000`, `PROD_HOST=https://example.com`):

```bash
curl -sS "$ORIGIN/llms.txt" \
  | grep -oE "${PROD_HOST}[^ )>]+" \
  | sort -u \
  | while read -r url; do
      local_url="${url/$PROD_HOST/$ORIGIN}"
      code=$(curl -sS -o /dev/null -w '%{http_code}' "$local_url")
      printf '%s  %s\n' "$code" "$url"
    done
```

Every line must print `200`. Any `307`/`308` means a locale prefix or trailing-slash mismatch; any `404` means a stale slug.
