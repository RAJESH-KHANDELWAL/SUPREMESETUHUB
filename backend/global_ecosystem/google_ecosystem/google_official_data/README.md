# Google Official Data — Global Master Research Catalogue

Canonical research catalogue for publicly documented Google products, services, platforms, policies, business operations and technical documentation.

## Verified baseline (snapshot 2026-12-04)

- Google Products Directory: **109 unique exact-display-name entries**, deduplicated across three overlapping filters (all, business, developers). There are now **109 matching product research folders** under `products/`. This is a snapshot count, not Google's complete lifetime inventory.
- Google Cloud commercial catalogue: **79 visible names in the checked-in partial extract**; Google's official page headline states 150+. The extract is not exhaustive.
- Google Cloud documentation product list: **188 documentation references across 14 categories**; these are not necessarily 188 distinct commercial products.
- [Discovery snapshot](google_api_discovery_directory.json) retrieved 2027-01-02 from [Google APIs](https://www.googleapis.com/discovery/v1/apis). The normalized records retain IDs, names, versions, discovery URLs and preferred flags. Counts describe the captured directory only.
- These catalogues overlap and have different scopes. **Never sum their counts into one Google total.**

## Structure

- `products/`: 109 separate folders, one per exact deduplicated display name. Each currently has a research checklist; detailed product-specific profiles remain pending verification.
- `company/`: Alphabet and Google corporate structure and reporting.
- `global_operations/`: countries, regions, languages, infrastructure and availability.
- `india/`: India-specific services, payments, languages, availability and compliance.
- `technical_architecture/`: public architecture evidence mapped cautiously to the repository's seven layers.
- `policies/`: platform policies, including sexual content, nudity, pornography, intimacy, AI-generated content and child safety.
- `history/`: dated launches, changes, renames and retirements.
- `research_and_audit/`: source and evidence register.


## Catalogue reconciliation

- `google_official_catalogue_master_index.json` reconciles four distinct official source families without adding their counts together: the Google Products Directory snapshot (109), the partial Cloud commercial extract (79 visible names; official headline 150+), the Cloud documentation quick reference (188 references across 14 categories), and the Google API Discovery directory (payload count pending).
- These numbers use different counting units. They are not a combined Google product total.
- `google_cloud_documentation_product_list.json` is a documentation reference inventory; individual entries must be classified as products, services, tools, APIs, or features before package creation.

## Evidence rules

Prefer official Google/Alphabet documentation, policy pages, filings and developer references. Every material claim must include source URL, title, retrieval date, geography and evidence status. Separate verified facts, official marketing claims, third-party reporting, inference and unknowns. Do not claim access to private internal systems. Do not assume every product has a public API or belongs in every backend layer. Sexual topics are researched as policy, education, health-information, safety and compliance subjects; do not store explicit sexual media.

Directory source: https://about.google/products/ . Snapshot: `google_products_directory.json`.
