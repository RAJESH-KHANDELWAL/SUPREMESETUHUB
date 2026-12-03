# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities. API transport delegates relationship semantics to the canonical CORE policy.

## Package layout

- `manager.py` / `manager.php`: root package entry points.
- `routes.py`: HTTP route declarations, including CORE-backed validation.
- `service.py`: read-only local relationship registry.
- `integration/core_adapter.py`: in-process adapter to the canonical CORE manager and policy.
- `integration/contract.json`: shared API-to-CORE contract.
- `category_inventory.json` and `category_loader.py`: 38 implemented category package entries.
- `official_global_inventory/global_relationships_master_inventory.json`: project-curated master inventory covering 49 relationship domains and cross-cutting classification requirements.
- `coverage_areas/`: area-specific relationship and query contracts for all 301 master-inventory coverage areas.
- `schema/`: JSON Schema contracts.
- `data/`: local relationship records, standards references and capability registry.
- `test/`: API contract tests.
- Each category package has API-specific modules and entry points.
- `validate_structure_count.py`: recursive API-only file/folder counter and 2,468-file + 2,468-directory minimum validator.
- `structure_inventory.json`: measured count snapshot for the recorded revision.

The 38 package entries are an implementation inventory, not the limit of the relationship taxonomy. The 49-domain master inventory is a separate conceptual coverage inventory. Neither is claimed to be a single official universal taxonomy.

## Folder/file target

<badge>Target met</badge>

At commit `5177cc9e91e35d458bcf1729e3489a49dedcf1f1`, the untruncated recursive GitHub tree audit counted:

- **2,469 directories** (including the ecosystem root)
- **3,575 files**
- **6,044 combined entries**

The API independently exceeds the minimum of 2,468 directories and 2,468 files. CORE entries are never included in the API count. The local Python validator command is `python validate_structure_count.py`; it was not executed as part of this GitHub tree audit.

## Runtime API-to-CORE integration

The API adapter imports the canonical CORE manager and delegates relationship validation to CORE policy. The API does not maintain a second authoritative predicate policy.

- `GET /api/v1/global-api-ecosystem/global/entity-relationships/integration-status` reports in-process CORE availability.
- `POST /api/v1/global-api-ecosystem/global/entity-relationships/validate` validates one submitted relationship record through CORE. It does not persist the record.
- CORE import failures are surfaced as HTTP 503; policy rejection is surfaced as HTTP 422.

This is in-process package integration only. It does not establish external provider connectivity, authentication, persistence, identity verification, consent verification or independent verification of real-world claims.

## Existing endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships/categories
- GET /api/v1/global-api-ecosystem/global/entity-relationships/official-sources
- GET /api/v1/global-api-ecosystem/global/entity-relationships/official-sources/{source_id}

## Safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Record source, jurisdiction, effective dates and review status. Sensitive personal data requires lawful purpose, minimization, access controls and applicable consent. Adult-related domains must remain lawful, age-restricted to adults and consent-based.
