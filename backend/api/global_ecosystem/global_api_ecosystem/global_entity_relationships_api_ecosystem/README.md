# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities. API is the secure transport and provider-integration plane for canonical semantics owned by CORE. Existing subject folders classify project domains; they do not imply an exhaustive global taxonomy or separate provider integrations.

## Architecture
- `architecture/MASTER_ARCHITECTURE.md`: API responsibilities and boundaries.
- `architecture/architecture_manifest.json`: machine-readable API layer map.
- `contracts/entity/`, `contracts/relationship/` and `contracts/classification/`: versioned contract ownership.
- `endpoints/entity/`, `endpoints/relationship/` and `endpoints/classifications/`: resource endpoint ownership.
- `integration/providers/`: provider adapter contracts.
- `security/`: authentication and authorization.
- `events/webhooks/`: event delivery contracts.
- `observability/audit/`: audit and operational visibility.
- `developer_experience/sdk/`: SDK, CLI and documentation ownership.

## Existing machine-readable registries
- `data/official_interoperability_standards_registry.json`: W3C/IETF graph exchange, query, validation, identifier and HTTP transport specifications.
- `data/api_capability_registry.json`: local read-only routes and explicitly unimplemented capabilities.
- `data/entity_relationships.json`: runtime relationship records; intentionally empty.
- `schemas/relationship-record.schema.json`: JSON Schema record contract.

The standards registry does not imply every listed protocol is implemented. There is no SPARQL or GraphQL endpoint, external provider integration, write API or automated verification at this stage.

## Official API/provider research
Machine-readable catalog: `global_entity_relationships_official_api_inventory.json`. It includes first-party documented API/service or government dataset API interfaces such as GLEIF, UK Companies House, U.S. SEC EDGAR, India OGD Company Master Data, Singapore ACRA, Corporations Canada, ASIC restricted register API services, OpenCorporates, LSEG PermID and Wikidata. Government registers, identifier services, data portals, aggregators and community graphs retain distinct source classes, access terms, coverage and limitations.

## Canonical relationship vocabulary
The existing shared registry accepts 21 relationship types: owns, operates, publishes, distributes, parent_of, subsidiary_of, brand_of, founded_by, partner_of, resells, provides_api_to, hosts_content_for, licenses_content_to, age_verifies_for, verifies_consent_for, moderates_for, processes_payments_for, handles_payouts_for, provides_safety_support_to, supplies_technology_to and affiliated_with. CORE remains the canonical definition source.

## Record contract
- Required: stable relationship_id, source_entity_id, target_entity_id and canonical relationship_type.
- Optional verification_status: UNVERIFIED (default), PENDING_REVIEW, VERIFIED, REJECTED or EXPIRED.
- Optional source_urls: absolute HTTP(S) evidence URLs.
- Optional metadata: JSON object.
- Relationship IDs must be unique; source and target must be non-empty and different; VERIFIED records require at least one valid HTTP(S) evidence URL.
- JSON Schema: `schemas/relationship-record.schema.json`.

The registry starts empty. No relationship, ownership, affiliation, consent, licensing, API access or legal status is asserted until evidence is supplied and reviewed.

## Existing read-only endpoints
- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=owns

Unknown relationship-type filters return a validation error rather than silently returning an empty result.

## Capability tiers
Normal, Standard, Advanced, Enterprise and Supreme are capability/governance labels only; they do not imply integration, entitlement, verification or service guarantees.

## Integration and security boundary
All catalog entries remain `NOT_IMPLEMENTED`; credentials remain `NOT_CONFIGURED`; live validation remains `NOT_RUN`. Canonical entity and predicate IDs come from CORE. Provider-specific fields require namespaced extensions and explicit mappings. Preserve source record references, retrieval timestamps, jurisdiction and transformation lineage. Mutating endpoints remain disabled until authentication, authorization, idempotency, governance and audit controls are implemented and reviewed. No credentials or secrets are committed to source control.
