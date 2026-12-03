# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities.

## Package layout

- `manager.py` / `manager.php`: root package entry points.
- `routes.py`: HTTP route declarations.
- `service.py`: read-only application service.
- `category_inventory.json` and `category_loader.py`: 38 implemented category package entries.
- `official_global_inventory/global_relationships_master_inventory.json`: expanded project-curated master inventory covering 48 relationship domains and cross-cutting classification requirements.
- `schema/`: JSON Schema contracts.
- `data/`: local relationship records, standards references and capability registry.
- `test/`: API contract tests.
- Each category package has API-specific modules and entry points.

The 38 package entries are an implementation inventory, not the limit of the relationship taxonomy. The 48-domain master inventory is a separate conceptual coverage inventory. Neither is claimed to be a single official universal taxonomy.

## Standards and authority boundaries

See `data/official_interoperability_standards_registry.json`. It distinguishes standards bodies, technical specifications, API design guidance and jurisdictional registries by authority and scope. No single source defines every entity or relationship.

## Current capabilities

See `data/api_capability_registry.json`. Current scope is local read-only lookup. Write APIs, connected authentication, external provider integrations, persistent database storage and live relationship verification are not implemented.

## Endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships/categories

## Safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Record source, jurisdiction, effective dates and review status. Sensitive personal data requires lawful purpose, minimization, access controls and applicable consent. Adult-related domains must remain lawful, age-restricted to adults and consent-based.
