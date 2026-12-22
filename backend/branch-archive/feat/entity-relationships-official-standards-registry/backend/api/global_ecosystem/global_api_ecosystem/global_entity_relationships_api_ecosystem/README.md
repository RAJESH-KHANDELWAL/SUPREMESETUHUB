# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities.

## Package layout

- `manager.py` / `manager.php`: root package entry points.
- `routes.py`: HTTP route declarations.
- `service.py`: read-only application service.
- `category_inventory.json` and `category_loader.py`: 36 category package inventory and discovery.
- `schema/`: JSON Schema contracts (singular directory name).
- `data/`: local relationship records, standards references and capability registry.
- `test/`: API contract tests (singular directory name).
- Each category package has `manager.py` and `manager.php`, plus its API-specific `auth/`, `endpoints/`, `event/`, `model/`, `schema/`, `service/` and `test/` packages.

The 36 categories are a project-curated domain taxonomy, not an official global taxonomy and not 36 external provider integrations.

## Standards and authority boundaries

See `data/official_interoperability_standards_registry.json`. It distinguishes W3C Recommendations, IETF standards, Google API design guidance, GLEIF/ISO identity and parent-reporting standards, and Indian government registries. These sources have different authority and scope. No single source defines every entity or relationship.

The 21 relationship predicates are project-canonical terms, not a universal official list. Their definitions are in the CORE `data/relationship_type_registry.json`. The registry starts empty; no ownership, affiliation, consent, licensing or API access claim is asserted without evidence.

## Current capabilities

See `data/api_capability_registry.json`. Current scope is local read-only lookup. Write APIs, connected authentication, external provider integrations, persistent database storage and live relationship verification are not implemented.

## Endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships/categories

## Safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Record source, jurisdiction, effective dates and review status. Sensitive personal data requires lawful purpose, minimization, access controls and applicable consent. Adult-only domains must remain lawful, age-restricted to adults and consent-based.
