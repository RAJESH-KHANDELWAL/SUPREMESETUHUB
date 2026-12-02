# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

API is the secure transport and provider-integration plane for the canonical entity and relationship semantics owned by CORE. The pre-existing subject directories are project domain areas; they are not an exhaustive global taxonomy and do not imply separate provider integrations.

## Architecture entry points
- `architecture/MASTER_ARCHITECTURE.md`: API responsibilities and boundaries.
- `architecture/architecture_manifest.json`: machine-readable API layer map.
- `contracts/entity/`: entity request/response contract ownership.
- `contracts/relationship/`: relationship assertion contract ownership.
- `endpoints/entity/` and `endpoints/relationship/`: resource endpoint ownership.
- `integration/providers/`: provider adapter contracts.
- `security/`: authentication and authorization boundaries.
- `events/webhooks/`: event delivery contracts.
- `observability/audit/`: audit and operational visibility.
- `developer_experience/sdk/`: SDK, CLI and documentation ownership.

## Official API/provider research
Machine-readable catalog: `global_entity_relationships_official_api_inventory.json`.

The catalog includes first-party documented API/service or government dataset API interfaces such as GLEIF, UK Companies House, U.S. SEC EDGAR, India OGD Company Master Data, Singapore ACRA, Corporations Canada, ASIC's restricted register API services, OpenCorporates, LSEG PermID and Wikidata. These are not equivalent source types: government registers, identifier services, data portals, aggregators and community graphs must retain their own source class, access terms, coverage and limitations.

The broader CORE source register also includes standards and authorities that are not API providers. A technical standard, government information portal or public search page must not be counted as a live API connector.

## API contract rules
- Canonical entity and predicate IDs come from CORE.
- Provider-specific fields require namespaced extensions and explicit mappings.
- Preserve source record references, retrieval timestamps, jurisdiction and transformation lineage.
- A relationship assertion submitted through an API is not automatically accepted or verified.
- Mutating endpoints remain disabled until authentication, authorization, idempotency, governance and audit controls are implemented and reviewed.
- No credentials or secrets are committed to source control.

## Resource model
Planned resource families include entities, identifiers, relationships, relationship evidence, sources, standards, graph traversal and event subscriptions. Each endpoint must define schema version, scopes, pagination, filtering, errors, rate limits and audit behavior.

## Integration readiness
All catalog entries remain `NOT_IMPLEMENTED`; credentials remain `NOT_CONFIGURED`; live validation remains `NOT_RUN`. Official API documentation is evidence that an interface is documented, not evidence that this repository has connected to it.

## Implementation boundary
The new folders and managers define architecture ownership and contract entry points. They do not constitute deployed endpoints, production connectors, persistent storage or a verified relationship service. See `architecture/MASTER_ARCHITECTURE.md` for production acceptance gates.
