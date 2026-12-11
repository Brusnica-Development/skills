# CSP host matrix & verification recipes

## Provider host matrix

| Provider | `script-src` | `connect-src` | `img-src` | `frame-src` / `form-action` |
| --- | --- | --- | --- | --- |
| **Umami Cloud** | `https://cloud.umami.is` | `https://gateway.umami.is` `https://cloud.umami.is` | — | — |
| **Umami self-hosted** | `https://analytics.example.com` | `https://analytics.example.com` | — | — |
| **Meta Pixel (2.9.x)** | `https://connect.facebook.net` | `https://www.facebook.com` | `https://www.facebook.com` | Both need `https://www.facebook.com` |
| **Google Analytics 4** | `https://www.googletagmanager.com` | `https://*.google-analytics.com` `https://*.analytics.google.com` | `https://*.google-analytics.com` | — |
| **Plausible Cloud** | `https://plausible.io` | `https://plausible.io` | — | — |

## Check for duplicate security headers

```bash
curl -sSI "https://example.com/" \
  | grep -iE '^(content-security-policy|x-frame-options|referrer-policy|x-content-type-options|x-powered-by):' \
  | sort -f
```

Flag any header appearing twice (common when nginx / CloudPanel adds defaults on top of `next.config.ts`).

## Verify beacons in headless Chrome

```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --dump-dom --virtual-time-budget=5000 \
  --log-net-log=/tmp/csp-netlog.json "https://example.com/" >/dev/null 2>&1

python3 - <<'EOF'
import json
data = json.load(open("/tmp/csp-netlog.json", encoding="utf-8"))
for ev in data.get("events", []):
    url = (ev.get("params") or {}).get("url", "")
    if any(h in url for h in ("gateway.umami.is/api/send", "facebook.com/tr", "google-analytics.com/g/collect")):
        print(url)
EOF
```

Also inspect stderr/console for `Refused to connect to` or `Refused to send form data to` — zero CSP violations is required before shipping.
