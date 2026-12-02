# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared API surface for source-aware directed relationships between canonical entities. API is the secure transport and provider-integration plane; CORE owns canonical semantics, taxonomies, standards references, evidence rules and governance. Existing subject folders are useful project domains, not a complete global universe.

## Architecture packages
- `architecture/MASTER_ARCHITECTURE.md`: API responsibilities and security boundaries.
- `architecture/architecture_manifest.json`: machine-readable API layer map (15 responsibility layers).
- `contracts/entity/`, `contracts/relationship/`, `contracts/classification/`: versioned request/response contracts.
- `endpoints/entity/`, `endpoints/relationship/`, `endpoints/classifications/`: endpoint ownership.
- `integration/providers/`: provider adapter contracts.
- `security/`: authentication and authorization.
- `events/webhooks/`: event delivery contracts.
- `observability/audit/`: audit and operational visibility.
- `developer_experience/sdk/`: SDK, CLI and documentation ownership.
- `standards/`: read-only adapter to CORE's canonical standards catalog.

## Canonical CORE references
- CORE entity taxonomy: 279 project-defined draft entity classes.
- CORE relationship taxonomy: 177 project-defined draft predicates; not all are promoted to runtime API vocabulary.
- CORE domain families: 32 project-defined families.
- CORE standards/design reference catalog: 14 curated entries.
- CORE authority/source register: 28 curated source records.
- API provider inventory: ten documented API or dataset interfaces with access, jurisdiction and coverage limitations.

These are curated project snapshots, not a universal official global taxonomy. Project terms remain drafts and must not be represented as official UN, ISO, W3C or government classifications. Every relationship assertion defaults to `UNVERIFIED`.

## Runtime vocabulary and record contract
The existing root runtime registry currently validates 21 relationship labels. This runtime vocabulary is distinct from the broader 177-predicate draft taxonomy in CORE; promotion requires semantic review, inverse/domain-range rules, qualifier schemas, compatibility tests and an explicit version change.

- Required: stable `relationship_id`, `source_entity_id`, `target_entity_id` and canonical `relationship_type`.
- Default verification: `UNVERIFIED`.
- Optional evidence: absolute HTTP(S) source URLs and structured evidence references.
- Optional metadata: JSON object.
- Relationship IDs must be unique; source and target must be non-empty and different; VERIFIED records require valid evidence.
- JSON Schema: `schemas/relationship-record.schema.json`.

The runtime relationship registry starts empty. No ownership, affiliation, consent, licensing, API access or legal status is asserted until evidence is supplied and reviewed.

## Standards and interoperability
`standards/manager.py` and `standards/manager.php` read the CORE-owned `standards/catalog.json`; no duplicate API standards catalog is maintained. Google AIP-121/AIP-191 are vendor design guidance, IETF RFC 3986/9110 are protocol standards, and GLEIF Level 2 is a scoped parent-relationship policy/data standard. Their record types and limitations remain distinct.

There is no SPARQL or GraphQL endpoint, external provider integration, write API or automated relationship verification enabled by this architecture foundation.

## Official API/provider research
Machine-readable catalog: `global_entity_relationships_official_api_inventory.json`. It includes first-party documented interfaces such as GLEIF, UK Companies House, U.S. SEC EDGAR, India OGD Company Master Data, Singapore ACRA, Corporations Canada, ASIC restricted register API services, OpenCorporates, LSEG PermID and Wikidata. Government registers, identifier services, data portals, aggregators and community graphs retain distinct source classes, access terms, coverage and limitations.

## Existing read-only endpoints
- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=owns

Unknown relationship-type filters return a validation error rather than silently returning an empty result.

## Capability tiers
Normal, Standard, Advanced, Enterprise and Supreme are capability/governance labels only; they do not imply integration, entitlement, verification or service guarantees.

## Integration and security boundary
All catalog integrations remain `NOT_IMPLEMENTED`; credentials remain `NOT_CONFIGURED`; live validation remains `NOT_RUN`. Canonical entity and predicate IDs come from CORE. Provider-specific fields require namespaced extensions and explicit mappings. Preserve source record references, retrieval timestamps, jurisdiction and transformation lineage. Mutating endpoints remain disabled until authentication, authorization, idempotency, governance and audit controls are implemented and reviewed. No credentials or secrets are committed to source control.
