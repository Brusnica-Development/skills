# Framework notes

## Next.js (App Router)

- One `lib/seo` module holds the ids, `organizationJsonLd()`, `websiteJsonLd()` and the page-type generators.
- A server component renders a block:

  ```tsx
  export function JsonLd({ data }: { data: Record<string, unknown> }) {
    const json = JSON.stringify(data).replaceAll("<", "\\u003c");
    return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />;
  }
  ```

  The escaping is what makes `dangerouslySetInnerHTML` safe here; keep it inside the component so no caller can forget it.
- Render blocks in the page component (server side), next to the content they describe. `generateMetadata` has no JSON-LD slot.
- Multilingual sites: one node per entity across locales — the same `@id` — with `inLanguage` on page-level nodes; localized names go in `alternateName` or per-locale page nodes, not in a second Organization.

## Astro

- Same module; render with `<script type="application/ld+json" set:html={json} />` where `json` is already escaped.

## WordPress

- Yoast and Rank Math output a full graph with `#organization` and `#website` ids. Configure the organization in the plugin and extend its graph through the plugin's filters (`wpseo_schema_graph`, `rank_math/json_ld`) instead of printing a second Organization from the theme.

## Plain HTML / static generators

- Put site-level nodes in the home page template and page-type nodes in each template; generate them from the same front matter or data files the template renders.
