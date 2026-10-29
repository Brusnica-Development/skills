---
name: geo-audit
description: GEO audit — checks how visible a website is to AI assistants and AI search (ChatGPT, Claude, Perplexity, Google AI Overviews) and fixes what blocks them. Use for a GEO / AEO / AI-visibility audit, "why doesn't ChatGPT know my site", AI crawlers in robots.txt, llms.txt, or «GEO-аудит», «сайт для нейросетей» — on a live URL, a codebase, or both.
---

# geo-audit

An evidence-first audit. Every finding carries proof — a command's output, an HTTP status, a quoted line — and a fix. A check you could not run is reported as not run, with the reason; it never turns into a pass.

AI visibility rests on four layers, checked in this order because each depends on the one before: **access** (may AI crawlers fetch the page), **content** (is the text in the HTML they get), **entity** (do they understand who this is), **answers** (is there something worth quoting).

## 1. Scope

Establish what you have:

- **Live URL** — needed for every access and content check. Use the production origin, not a preview.
- **Codebase** — needed to fix anything and to find causes (middleware, rendering mode, metadata helpers).
- Both is best. With only a codebase, run the build and serve it locally; say which checks that leaves unproven (CDN rules, bot protection, real robots.txt).

Pick 3–6 key URLs: the home page, one money page per type (service, product, article), and any page the user cares about.

## 2. Checks

Run every check below against the key URLs. Commands and parsing rules are in [references/checks.md](references/checks.md); crawler tokens and what each one does are in [references/ai-crawlers.md](references/ai-crawlers.md).

**Access**

- A1. `/robots.txt` returns 200 as text. Work out the *effective* rule for each AI token from the most specific group naming it (RFC 9309) — a token named in its own group ignores `User-agent: *` entirely, including its Disallow lines.
- A2. The site's intent per crawler class — training, search, user fetch — matches what the owner wants. Ask when unknown; the common choice is block training, allow search and user fetch.
- A3. Fetched with each AI user agent, key URLs return the same 200 and the same content as a browser. Watch for geo or language redirects applied to bots, bot challenges (Cloudflare, WAF), 403/429, and redirect chains.
- A4. The sitemap is listed in robots.txt, returns 200, and its URLs return 200 with a self canonical.

**Content**

- C1. The raw HTML (no JavaScript) of each key URL contains the H1, the main body text and the key facts (prices, contacts, offer). Client-rendered content is invisible to most AI fetchers.
- C2. One H1, a descriptive title and meta description, a self canonical; hreflang pairs are reciprocal on multilingual sites.

**Entity**

- E1. JSON-LD parses on every key URL. The home page declares Organization (or LocalBusiness) and WebSite once, each with a stable `@id`; other blocks reference those ids instead of redeclaring the organization.
- E2. The brand name is identical across title, `og:site_name`, JSON-LD `name`, and the visible header; real alternative spellings sit in `alternateName`. A name that collides with another known entity is disambiguated in text (about page, FAQ, llms.txt).
- E3. `/llms.txt` exists at the root, returns 200 as text, has an H1, a one-line summary and absolute links that return 200. It is a cheap, low-certainty signal: report it, rank it below A–C.

**Answers**

- Q1. Each key page states its answer in the first paragraph: what this is, for whom, price or range, where. Marketing slogans in that slot fail.
- Q2. Facts an assistant would quote — prices, terms, locations, dates — are written as text, not only in images or widgets; FAQ answers are visible on the page.

The audit is complete when every check above has a status — pass, fail, or not run — with evidence attached to each.

## 3. Report

One table, ordered by impact (access failures first, then content, entity, answers):

| Check | Status | Evidence | Fix |
|---|---|---|---|

Then a short plan: what to fix first and why. Be plain about certainty — access and content failures are definite blockers; entity and answer work raises the odds of being cited; nobody can guarantee an AI citation, and no search engine has confirmed using llms.txt for ranking.

## 4. Fix

With a codebase, offer to implement the fixes, framework-aware: robots and sitemap from code (`app/robots.ts`, `app/sitemap.ts` in Next.js), llms.txt generated at build time from the same content as the pages, JSON-LD through one helper module so the organization lives in a single place. After fixing, rerun the failed checks and show the new evidence.
