# GEO audit

Checks how visible a website is to AI assistants and AI search — ChatGPT, Claude, Perplexity, Google AI Overviews — and fixes what blocks them.

Claude works through four layers in order: **access** (robots.txt rules per AI crawler, bot redirects, WAF blocks), **content** (is the text in the HTML without JavaScript), **entity** (one schema.org Organization with a stable `@id`, consistent brand name, llms.txt) and **answers** (does each key page state its answer up front). Every finding comes with evidence — a status code, a command's output, a quoted line — and a fix. With a codebase, it can implement the fixes and rerun the checks.

## Use

Ask Claude:

- "Run a GEO audit on https://example.com"
- "Why doesn't ChatGPT know about my site?"
- «Проверь сайт для нейросетей: https://example.com»

Point it at the repository as well to get fixes, not just a report.

## Needs

- `curl` and Python 3 (standard library only).
- Network access to the site you audit.

## Limits

- curl can fake a crawler's user agent, not its IP reputation: if a WAF or bot protection sits in front of the site, the skill flags it and asks you to check its settings.
- Nobody can guarantee being cited by an AI assistant. The audit removes blockers and raises the odds.

Free tools for the fixes: [robots.txt for AI bots](https://brusnica.dev/en/tools/robots-txt-ai-bots), [llms.txt generator](https://brusnica.dev/en/tools/llms-txt-generator), [JSON-LD generator](https://brusnica.dev/en/tools/json-ld-generator).
