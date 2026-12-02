# GLOBAL ENTITY RELATIONSHIPS — MASTER ARCHITECTURE

## Mission
Provide a source-aware, jurisdiction-aware and temporally accurate model of entities and the relationships asserted between them. The system is designed as two independently governed ecosystems: CORE defines canonical meaning and evidence policy; API exposes controlled access and provider integration.

## Important scope distinction
The existing subject folders are a project taxonomy slice, not the universe of entities or relationships. This architecture introduces extensible domain-family, entity-class, predicate, authority and standards registries. No universal official global list exists for every possible entity or relationship. Official classifications are adopted only within their stated scope; project-defined concepts are labelled as such.

## System boundaries
- CORE is the canonical semantic/control plane. It owns identifiers, ontology, relationship semantics, graph constraints, temporal interpretation, provenance, source authority, jurisdiction, governance, lifecycle and conformance.
- API is the transport/access plane. It owns public contracts, authentication, authorization, query endpoints, provider adapters, ingestion orchestration, events, quotas, audit and SDKs.
- Provider data is an observation or assertion with provenance; it is not automatically truth.
- A relationship assertion is not verified merely because a provider returned it or a URL is present.
- CORE must not silently infer sensitive personal relationships or private attributes.

## Canonical assertion model
Every relationship assertion must be modelled as a first-class record:
1. assertion_id — immutable internal identifier;
2. subject_entity_id — canonical source entity;
3. predicate_id — controlled relationship predicate;
4. object_entity_id — canonical target entity;
5. qualifiers — role, share, control basis, capacity, scope or other predicate-specific fields;
6. valid_time — when the relationship is asserted to hold in the real world;
7. transaction_time — when the system recorded the assertion;
8. jurisdiction — governing territory, if applicable;
9. evidence[] — source record, URL/URI, document identifier, retrieval timestamp and locator;
10. provenance — provider, source authority, transformation and reviewer;
11. status — PROPOSED, PENDING_REVIEW, ACCEPTED, DISPUTED, REJECTED, EXPIRED or SUPERSEDED;
12. confidence — methodology-bound assessment, never a substitute for evidence;
13. access_policy — lawful purpose, visibility and retention controls.

## Entity identity model
An entity has an internal immutable ID and zero or more external identifiers. Each identifier carries namespace, issuer, jurisdiction, value, validity period, status, source and match method. Names are labels, not stable identifiers. Entity resolution must preserve competing candidates and must not merge records solely on name similarity.

## Relationship semantics
Predicates are typed, directional and versioned. Inverse predicates are declared only where logically valid. Symmetric, transitive, irreflexive, acyclic or functional characteristics require explicit reviewed semantics. No transitivity or inverse is inferred merely from natural-language similarity. Reified assertions support qualifiers, evidence and time.

## Temporal semantics
Store valid-time and transaction-time separately. Preserve historical assertions, source corrections and supersession. Never overwrite an old relationship in a way that destroys audit history.

## Evidence and verification
Evidence is attached to the individual assertion. Record source authority, source class, jurisdiction, publication/retrieval dates, record locator, document hash where lawful, and extraction method. Statuses are distinct: SOURCE_DOCUMENTED, SOURCE_RECORD_RETRIEVED, EVIDENCE_REVIEWED, ASSERTION_ACCEPTED, ASSERTION_DISPUTED. A source's existence or API availability does not prove any specific relationship.

## Authority and standards model
Maintain separate registries for:
- normative standards and specifications;
- government registries and statutory authorities;
- international identifier authorities;
- official statistical classifications;
- official open-data portals;
- commercial data providers and aggregators;
- community-maintained knowledge graphs.
Each record includes authority class, jurisdiction, scope, official documentation, API availability, licensing/access, freshness, limitations and review status.

## CORE package boundaries
- taxonomy: domain families, entity classes and relationship predicates;
- identity: identifier namespaces, resolution and reconciliation;
- graph: assertion model, traversal and graph integrity;
- sources: source authority registry and source observations;
- standards: standards catalogue and versioned mappings;
- provenance: evidence and source lineage;
- governance: policy, privacy, consent and stewardship;
- jurisdiction: territory, legal applicability and legal-form mapping;
- lifecycle: temporal state transitions;
- validation: schemas, SHACL shapes and conformance;
- quality: duplicates, conflicts and confidence methodology;
- audit: immutable decision/change history.

## API package boundaries
- contracts: versioned entity and relationship schemas;
- endpoints: entity, relationship, search, graph and evidence resources;
- security: authentication, authorization, secrets and rate controls;
- integration: provider adapters, ingestion and synchronization;
- events: domain events, webhooks and subscriptions;
- observability: audit, metrics, traces and health;
- developer_experience: SDKs, CLI, examples and API documentation.

## Required acceptance gates before production
1. Source catalog entries reviewed against first-party documentation and terms.
2. Entity and predicate definitions approved with stable IDs and deprecation policy.
3. Identifier matching tested for false merges and ambiguous candidates.
4. Temporal, provenance and jurisdiction rules covered by automated tests.
5. Sensitive data, consent, access and retention policies reviewed.
6. Provider adapters pass contract, rate-limit, failure and replay tests.
7. Security review and operational runbooks complete.
8. No production-ready claim until deployment, monitoring, backup and incident response are demonstrated.

## Implementation status
This change establishes the master architecture, catalogs and manager entry points. It does not implement a production graph database, live provider integrations, legal verification service or unrestricted write API. Those capabilities remain explicitly disabled pending the acceptance gates above.
