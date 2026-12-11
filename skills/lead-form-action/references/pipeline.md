# Lead pipeline security & verification checklist

## HTML escaping for Telegram `parse_mode: "HTML"`

Never interpolate raw form input into Telegram HTML messages — a single `<` breaks `sendMessage` with HTTP 400:

```ts
function escapeHtml(value: string): string {
  return value.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
}
```

## Durable archive path

Store `leads.jsonl` **outside** the deployed source directory so `rsync --delete` or clean checkouts never erase leads:

```ts
const file = process.env.LEAD_LOG_PATH ?? path.join(process.cwd(), "..", "data", "leads.jsonl");
```

Always `await mkdir(path.dirname(file), { recursive: true })` before `appendFile`.

## Verification commands (`POST /api/lead`)

```bash
ORIGIN="http://127.0.0.1:3000"
ALLOWED="https://landing.example"

# 1. Unknown origin rejected with 403
curl -sS -o /dev/null -w '%{http_code}\n' -X OPTIONS -H "Origin: https://evil.example" "$ORIGIN/api/lead"

# 2. Allowed origin preflight returns 204
curl -sSI -X OPTIONS -H "Origin: $ALLOWED" "$ORIGIN/api/lead" | grep -iE '^(HTTP/|access-control|vary:)'

# 3. Honeypot returns 200 without storing
curl -sS -X POST -H "Origin: $ALLOWED" -H "Content-Type: application/json" \
  -d '{"site":"landing","contact":"bot@example.com","locale":"en","company":"SpamCo"}' \
  "$ORIGIN/api/lead"
```
