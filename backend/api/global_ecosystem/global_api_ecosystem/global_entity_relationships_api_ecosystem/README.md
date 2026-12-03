# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities.

## Package layout

- `manager.py` / `manager.php`: root package entry points.
- `routes.py`: HTTP route declarations.
- `service.py`: read-only application service.
- `category_inventory.json` and `category_loader.py`: 38 implemented category package entries.
- `official_global_inventory/global_relationships_master_inventory.json`: project-curated master inventory covering 49 relationship domains and cross-cutting classification requirements.
- `coverage_areas/`: area-specific relationship and query contracts for all 301 master-inventory coverage areas.
- `schema/`: JSON Schema contracts.
- `data/`: local relationship records, standards references and capability registry.
- `test/`: API contract tests.
- Each category package has API-specific modules and entry points.
- `validate_structure_count.py`: recursive API-only file/folder counter and 2,468-entry target validator.
- `structure_inventory.json`: measured count snapshot for this revision.

The 38 package entries are an implementation inventory, not the limit of the relationship taxonomy. The 49-domain master inventory is a separate conceptual coverage inventory. Neither is claimed to be a single official universal taxonomy.

## Folder/file target

<badge>Target met</badge> The API ecosystem currently contains **2,518 combined file and directory entries** (1,810 files + 708 directories, including the ecosystem root), independently exceeding its minimum target of 2,468 by 50 entries. CORE entries are never included in the API count.

Run `python validate_structure_count.py` to recheck the current checkout. The validator fails if the API-only count falls below 2,468.

## Coverage contracts and capability boundary

Each coverage-area folder contains a relationship contract; 235 coverage areas also have a dedicated query contract. These are project-curated interface specifications, not proof that a live route, external integration, database write, authentication flow or real-world verification service exists. Current API scope remains local read-only lookup.

## Standards and authority boundaries

See `data/official_interoperability_standards_registry.json`. It distinguishes standards bodies, technical specifications, API design guidance and jurisdictional registries by authority and scope. No single source defines every entity or relationship.

## Endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships/categories

## Safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Record source, jurisdiction, effective dates and review status. Sensitive personal data requires lawful purpose, minimization, access controls and applicable consent. Adult-related domains must remain lawful, age-restricted to adults and consent-based.
