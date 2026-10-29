# Types cheat sheet

What each common node needs. "Required" is what Google's rich results demand; "recommended" is what helps search engines and AI assistants understand the entity. Google's documentation for each feature is the authority when these differ.

## Organization / LocalBusiness

- Required: `name`, `url` (Organization); `name`, `address` (LocalBusiness).
- Recommended: `@id`, `logo` (square, ≥112px, crawlable), `alternateName`, `sameAs`, `contactPoint` or `telephone`/`email`, `legalName`, `address` (`PostalAddress` with `addressCountry` as ISO code).
- LocalBusiness adds: a specific subtype when one fits (`Restaurant`, `Dentist`, `Store`…), `geo` (`GeoCoordinates`, decimals), `openingHoursSpecification` (`dayOfWeek` as day names, `opens`/`closes` as `HH:MM`), `priceRange`, `image`.
- Ratings of the business on its own site do not earn review stars.

## WebSite

- `name`, `url` (home page URL), `alternateName`, `publisher: {"@id": …}`. Put it on the home page; Google reads the site name from here.

## Service

- `name`, `description`, `url`, `provider: {"@id": ORGANIZATION_ID}`, optional `areaServed`, `serviceType`, `offers`. No dedicated rich result; it helps entity understanding.

## Product + Offer

- Product: `name`, `image`; for snippets, also one of `offers`, `review`, `aggregateRating`.
- Offer: `price` (plain decimal, no grouping: `1500.00`), `priceCurrency` (ISO 4217), `availability` (`https://schema.org/InStock`…), `url`.
- `aggregateRating`: `ratingValue` within the scale (default 1–5), `reviewCount` > 0 — only from reviews visible on the page.

## Article / BlogPosting

- `headline`, `image`, `datePublished`, `dateModified`, `author` (`Person` or `{"@id": …}` with a `url`), `publisher: {"@id": ORGANIZATION_ID}`.

## FAQPage

- `mainEntity`: `Question` with `name` and `acceptedAnswer` (`Answer` with `text`, plain text). Since August 2023 Google shows FAQ rich results only for well-known government and health sites; keep the markup for understanding, not for the snippet.

## BreadcrumbList

- `itemListElement`: `ListItem` with `position` (from 1), `name`, `item` (absolute URL). The last item may omit `item`.

## WebApplication / SoftwareApplication

- `name`, `offers` (`price: "0"` for free), `applicationCategory`, `operatingSystem`; optional `aggregateRating` under the same rules as products.
