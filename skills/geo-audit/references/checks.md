# Check recipes

Commands for each check in SKILL.md. Run them with a real shell; paste the relevant output into the report as evidence. `$ORIGIN` is the production origin, `$URL` a key URL.

## A1. robots.txt

```bash
curl -sS -o robots.txt -w '%{http_code} %{content_type}\n' "$ORIGIN/robots.txt"
```

Parse into groups: a group is one or more consecutive `User-agent:` lines followed by rules. For each token in ai-crawlers.md:

1. Find the groups whose `User-agent` matches the token (case-insensitive). If several, merge them.
2. If none, the token falls back to the `*` group.
3. Within the chosen group, the longest matching path wins; on a tie, `Allow` beats `Disallow`.

Flag: a token with its own `Allow: /` group while `*` carries `Disallow` lines — those paths are now open to it. Flag 5xx: many crawlers treat an erroring robots.txt as "stop crawling the site".

## A3. Fetch as AI crawlers

```bash
for ua in "GPTBot" "OAI-SearchBot" "ChatGPT-User" "ClaudeBot" "Claude-User" "PerplexityBot" \
          "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"; do
  printf '%-14s ' "${ua%% *}"
  curl -sS -o /dev/null -A "$ua" -H 'Accept-Language: en-US' \
       -w '%{http_code} %{size_download}B -> %{redirect_url}\n' "$URL"
done
```

Repeat with `Accept-Language: ru` (or the site's main non-English language) — language redirects often fire only for some languages. A different status, a redirect, or a much smaller body for a bot than for the browser is a finding. A user agent string proves nothing about the real crawler's IP reputation: if a WAF or bot-protection product is in front, say so and recommend checking its bot settings, since curl cannot reproduce them.

In zsh, a variable holding several headers is not word-split; pass each `-H` literally or use bash.

## A4. Sitemap

```bash
curl -sS "$ORIGIN/sitemap.xml" | grep -oE '<loc>[^<]+' | sed 's/<loc>//' | head -50 > urls.txt
while read -r u; do printf '%s ' "$(curl -sS -o /dev/null -w '%{http_code}' "$u")"; echo "$u"; done < urls.txt
```

## C1. Content without JavaScript

```bash
curl -sS -A "OAI-SearchBot" "$URL" > page.html
python3 - <<'EOF'
import re, html
s = open("page.html", encoding="utf-8").read()
s = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", s)
print("H1:", [html.unescape(re.sub("<[^>]+>", "", h)).strip() for h in re.findall(r"(?is)<h1[^>]*>(.*?)</h1>", s)])
text = re.sub(r"\s+", " ", html.unescape(re.sub(r"(?s)<[^>]+>", " ", s))).strip()
print("words:", len(text.split())); print(text[:600])
EOF
```

Compare the extracted text with what the page shows in a browser. A near-empty body, a loading placeholder, or missing prices and contacts means the content is client-rendered.

## C2. Head tags

```bash
grep -oE '<title>[^<]*</title>|<meta name="description"[^>]*>|<link rel="canonical"[^>]*>|<link rel="alternate" hreflang="[^"]*"[^>]*>' page.html
```

For hreflang, fetch each alternate and confirm it links back.

## E1. JSON-LD

```bash
python3 - <<'EOF'
import re, json
s = open("page.html", encoding="utf-8").read()
blocks = re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', s)
ids, refs = set(), set()
def walk(n):
    if isinstance(n, dict):
        if "@id" in n and len(n) > 1: ids.add(n["@id"])
        elif "@id" in n: refs.add(n["@id"])
        for v in n.values(): walk(v)
    elif isinstance(n, list):
        for v in n: walk(v)
for i, b in enumerate(blocks):
    try:
        data = json.loads(b); walk(data)
        types = [d.get("@type") for d in (data.get("@graph", [data]) if isinstance(data, dict) else data)]
        print(i, "ok", types)
    except json.JSONDecodeError as e:
        print(i, "PARSE ERROR", e)
print("declared:", sorted(ids)); print("referenced:", sorted(refs))
EOF
```

Run on the home page and on each key URL. A reference that no page declares (usually the home page holds the Organization) is dangling. Two different `name` values for the organization across pages is a conflict.

## E3. llms.txt

```bash
curl -sS -w '\n%{http_code} %{content_type}\n' "$ORIGIN/llms.txt" | head -40
curl -sS "$ORIGIN/llms.txt" | grep -oE '\]\(https?://[^)]+' | sed 's/](//' | \
  while read -r u; do printf '%s %s\n' "$(curl -sS -o /dev/null -w '%{http_code}' "$u")" "$u"; done
```
