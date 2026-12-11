# llms.txt for Next.js

Generates `/llms.txt` at build time in Next.js App Router from the same data and translation files that power your pages — services, pricing, cases, docs, FAQ and multilingual links stay in sync automatically without maintaining a second hand-written Markdown file.

## Use

Ask Claude, in your Next.js project:

- "Add a build-time /llms.txt route generated from our content"
- "Our llms.txt is out of date — wire it to our messages and site config"
- «Сделай генерацию llms.txt на сборке Next.js»

## Needs

- A Next.js App Router codebase with structured content (`messages/*.json`, MDX, or config modules).
- `curl` to verify headers and links against the built app.

## Limits

- No major search engine has confirmed using `llms.txt` as a ranking signal; it helps AI assistants and coding agents read your site cleanly alongside `robots.txt`, server-rendered HTML and schema.org markup.

Draft a static file by hand with the free [llms.txt generator](https://brusnica.dev/en/tools/llms-txt-generator).
