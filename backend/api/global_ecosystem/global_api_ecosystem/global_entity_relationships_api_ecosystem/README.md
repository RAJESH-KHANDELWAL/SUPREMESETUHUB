# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities. The API exposes one common registry contract; the 36 category folders classify relationship domains and do not claim 36 independent provider integrations.

## Canonical taxonomy

The API taxonomy mirrors the 36 subject categories in GLOBAL ENTITY RELATIONSHIPS CORE. The data/ and tests/ directories are infrastructure, not categories. Category-specific descriptions live in their respective folders.

## Machine-readable registries

- `data/official_interoperability_standards_registry.json`: official W3C and IETF specifications relevant to graph exchange, querying, validation, identifiers and HTTP transport.
- `data/api_capability_registry.json`: implemented local read-only routes and explicit not-implemented capabilities.
- `data/entity_relationships.json`: runtime relationship records; currently intentionally empty.
- `schemas/relationship-record.schema.json`: JSON Schema record contract.

The standards registry identifies relevant specifications; it does not imply that every listed protocol is implemented here. In particular, there is no SPARQL or GraphQL endpoint, external provider integration, write API or automated verification at this stage.

## Canonical relationship vocabulary

The registry accepts exactly 21 relationship types: owns, operates, publishes, distributes, parent_of, subsidiary_of, brand_of, founded_by, partner_of, resells, provides_api_to, hosts_content_for, licenses_content_to, age_verifies_for, verifies_consent_for, moderates_for, processes_payments_for, handles_payouts_for, provides_safety_support_to, supplies_technology_to and affiliated_with. The CORE registry is the canonical definition source; API enum/schema alignment must be maintained when the vocabulary changes.

## Record contract

- Required: stable relationship_id, source_entity_id, target_entity_id and canonical relationship_type.
- Optional verification_status: UNVERIFIED (default), PENDING_REVIEW, VERIFIED, REJECTED or EXPIRED.
- Optional source_urls: an array of absolute HTTP(S) evidence URLs.
- Optional metadata: JSON object.
- Relationship IDs must be unique; source and target must be non-empty and different; VERIFIED records require at least one valid HTTP(S) evidence URL.
- JSON Schema: schemas/relationship-record.schema.json.

The registry starts empty. No relationship, ownership, affiliation, consent, licensing, API access or legal status is asserted until evidence is supplied and reviewed.

## Endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=owns

Unknown relationship-type filters return a validation error rather than silently returning an empty result.

## Capability tiers

- Normal: entity relationship lookup.
- Standard: source links, classifications and status metadata.
- Advanced: cross-platform mapping and review workflows.
- Enterprise: audit history, role-based review, regional policy and governance.
- Supreme: provenance tracking, change history and multi-region policy controls.

## Compliance and safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Store jurisdiction and applicable legal-review status where relevant. Adult-related services must be lawful, age-restricted to adults and consent-based. Exclude minors, non-consensual intimate imagery, exploitation, trafficking and illegal sexual content.

This API catalogs relationship metadata; it does not independently verify claims, host adult content, verify age, process payments or connect external APIs. Those functions require separate authorized integrations and verification.


## Canonical plural component packages

Every one of the 36 API category directories now has canonical `models/`, `schemas/`, `services/`, and `events/` packages. Each package contains `__init__.py`, `README.md`, `manager.py`, and `manager.php`. Existing singular compatibility directories (`model/`, `schema/`, `service/`, `event/`) are preserved; migration must be deliberate and test-backed.

The expanded layer responsibilities and request pipeline are documented in [architecture/MASTER_ARCHITECTURE.md](architecture/MASTER_ARCHITECTURE.md), with the machine-readable layer inventory in `architecture/architecture_manifest.json`.

These package managers are structural facades, not complete business implementations. Write operations, persistence, and live external integrations remain disabled until their security, governance, and runtime acceptance gates are met.
