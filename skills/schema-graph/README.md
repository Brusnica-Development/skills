# Schema graph

Adds schema.org structured data to a whole site as one connected graph: the organization and the website are declared once under stable `@id`s, and every page's blocks — services, products, articles, FAQs, breadcrumbs — point to them. Search engines and AI assistants then read your site as one company instead of a pile of near-duplicate ones.

Claude inventories the markup you already have (including SEO plugins), creates one module that owns the graph, adds a generator per page type fed by the same data the page shows, renders blocks safely in the server HTML, and verifies that every block parses and every `@id` reference resolves.

## Use

Ask Claude, in your project:

- "Add structured data to this site"
- "Our Organization schema is different on every page — fix it"
- «Сделай микроразметку schema.org для сайта»

## Needs

- A codebase: Next.js, Astro, WordPress or a static site generator are covered in the notes; other stacks work on the same principles.
- Python 3 or Node to parse the built HTML during verification.

## Limits

- Rich results are at the search engine's discretion; markup makes a page eligible, not guaranteed.
- Google's Rich Results Test and the Schema Markup Validator need a browser — the skill gives you the URLs to check.

Generate a single block by hand with the free [JSON-LD generator](https://brusnica.dev/en/tools/json-ld-generator).
