---
name: schema-graph
description: schema.org JSON-LD for a whole site as one connected graph — Organization and WebSite declared once under stable @id, every page's blocks pointing to them — wired into the framework. Use to add, fix or audit structured data, JSON-LD, schema markup or rich results («микроразметка»), or when an Organization is redeclared or conflicting across pages.
---

# schema-graph

Structured data is a **graph**: each real thing — the company, the website, a service, a product — is one **node** with a stable `@id`, declared once and referenced everywhere else as `{"@id": "…"}`. Search engines and AI crawlers merge nodes by `@id`, so a site that redeclares its organization on every page with slightly different details reads as several companies. Your job is to give every entity exactly one node and make every page point at it.

Markup describes what the page shows. Ratings, prices, FAQs and hours in JSON-LD exist on the visible page too, with the same values.

## 1. Inventory

Find every existing source of JSON-LD before writing any: grep the code for `application/ld+json`, check CMS and SEO plugins (Yoast, Rank Math, Next SEO and the like already emit a graph — extend it rather than add a second one), fetch the built HTML of the home page and one page per type.

List: the entities (organization or local business, website, people, products, services), the page types, and for each existing block — its `@type`, its `@id`, and where its data comes from. Done when every block on the site is in the list with its source.

## 2. Node ids and site-level nodes

Create one module that owns the graph — the single place the organization is defined:

- `ORGANIZATION_ID = ${origin}/#organization`, `WEBSITE_ID = ${origin}/#website` (add `#business`, `#person-<slug>` as needed). Ids are URLs on the site's canonical origin, fixed forever: changing one splits the entity.
- `organizationJsonLd()` — name, `alternateName` for real spellings of the brand, url, logo, contact point, `sameAs` profiles, legal name and address where public.
- `websiteJsonLd()` — name, `alternateName`, url, `publisher: {"@id": ORGANIZATION_ID}`. Google takes the site name shown in results from WebSite on the home page, so brand spellings belong here as well.

Render both on the home page only.

## 3. Page-type generators

One function per page type, fed by the same data the page renders, never by a copy:

- service → `Service` with `provider: {"@id": ORGANIZATION_ID}`
- product → `Product` with an `Offer` whose price and currency match the visible price
- article → `Article` / `BlogPosting` with `author` and `publisher` as `@id` references
- FAQ block → `FAQPage` built from the visible questions
- every inner page → `BreadcrumbList` matching the visible breadcrumb
- free tool or app → `WebApplication` / `SoftwareApplication` with a `0` offer

Required and recommended properties per type: [references/types.md](references/types.md).

## 4. Render

One component or helper renders a block: `JSON.stringify(data)` with `<` replaced by `<`, so a value containing `</script>` cannot end the tag. Output it in the server HTML — not every crawler runs JavaScript. Framework specifics: [references/frameworks.md](references/frameworks.md).

## 5. Verify

Build, fetch the HTML of the home page and one page per type, and for each:

- every block parses as JSON;
- the organization is declared on the home page and nowhere else declares a different one;
- every `{"@id": …}` reference resolves to a node declared on the site;
- values match the visible page (name, price, questions, breadcrumb).

Then give the user the URLs to run through Google's Rich Results Test and the Schema Markup Validator (and Yandex's validator for Russian-language sites); those need a browser.

Done when every page type has its generator, every reference resolves, and the checks above pass on every fetched page.
