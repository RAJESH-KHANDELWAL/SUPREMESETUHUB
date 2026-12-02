# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM — MASTER ARCHITECTURE

## 1. Purpose and boundary
CORE owns canonical entity references, relationship semantics, graph integrity, provenance, verification policy, lifecycle, and governance. It is transport-agnostic: no HTTP routes, OAuth flow, provider-specific SDK, scraping, or UI behavior belongs here.

**Current repository state:** 36 category packages are inventoried. The root control plane includes catalog, registry, metadata models, policy, manager, service, and orchestrator. Persistence and live relationship verification remain disabled. Component packages added here are structural facades until domain behavior is implemented.

## 2. Canonical domain model
### Entity reference
Required: `entity_id`, `entity_type`, `display_label` (optional/minimized), `status`, `jurisdiction`, `source_refs`, `created_at`, `updated_at`, `schema_version`.
Optional typed identifiers must include issuer, namespace, validity period, and visibility. Do not use email, phone, government ID, or biometric values as globally exposed identifiers.

### Relationship assertion
Required: `relationship_id`, `source_entity_id`, `target_entity_id`, `relationship_type`, `assertion_status`, `verification_status`, `valid_time`, `recorded_time`, `jurisdiction`, `provenance`, `created_at`, `updated_at`.
Optional: qualifiers, confidence (with method), evidence references, consent reference, legal basis, supersedes/superseded_by, and dispute reference.

### Predicate definition
Every predicate declares stable ID, label, definition, source/target domain, directionality, symmetry, inverse, cardinality, transitivity (only when justified), temporal behavior, allowed qualifiers, jurisdiction constraints, sensitivity classification, and deprecation status. Do not infer inverse predicates unless semantically valid.

## 3. Graph semantics
Represent relationships as directed assertions unless a predicate is explicitly symmetric. Keep direct ownership distinct from beneficial ownership, control, management, employment, agency, licensing, payment, and referral attribution. Preserve valid-time and transaction-time separately. Reject self-edges only where the predicate contract prohibits them. Detect cycles only for predicates whose semantics require acyclicity.

## 4. CORE layers
| Layer | Responsibility |
|---|---|
| Models | Canonical entity, predicate, assertion, evidence and lifecycle structures |
| Schemas | Versioned structural contracts and constraints |
| Services | Domain operations and validation orchestration |
| Events | Domain facts and lifecycle transitions, versioned |
| Capabilities | Explicit supported/unsupported operation declarations |
| Authentication | Normally delegated to API; service identity only for internal boundary |
| Security | Policy enforcement hooks, classification, minimization |
| Lifecycle | State transitions, expiry, revocation, supersession |
| Governance | Ownership, stewardship, approval, change control |
| Provenance | Evidence source, collection method, custody, attribution |
| Registry | Canonical IDs, catalogs, deduplication, aliases |
| Validation | Referential integrity, predicate constraints, temporal consistency |
| Jurisdiction | Applicable legal scope and effective dates |
| Standards | Controlled mappings and conformance declarations |

## 5. Lifecycle and verification are separate
Lifecycle: PROPOSED → ACTIVE → SUSPENDED / EXPIRED / REVOKED → ARCHIVED (subject to explicit transition rules).
Verification: UNVERIFIED → PENDING_REVIEW → VERIFIED or REJECTED; VERIFIED may later become EXPIRED or be withdrawn after dispute. A record can be ACTIVE but UNVERIFIED. Never conflate operational status with evidence confidence.

## 6. Provenance and evidence
Store source URI, publisher/issuer, retrieval time, evidence type, checksum where appropriate, license/terms, reviewer, verification method, and validity window. Keep raw evidence outside the graph in controlled storage. VERIFIED requires sufficient, current, independently reviewable evidence and an accountable reviewer; URL presence alone is not sufficient proof.

## 7. Governance and privacy
- Data minimization, purpose limitation, lawful basis, retention, correction, deletion, and access control.
- Sensitive personal relationships and attributes are not inferred.
- Adult-industry scopes require lawful 18+ context, consent/rights evidence, takedown and dispute mechanisms, age-assurance controls, and jurisdictional restrictions. Avoid storing raw identity documents, biometric templates, intimate content, or unnecessary health/sexual-life data.
- Ownership, affiliation, employment, romantic relationship, consent, and payment claims must not be conflated.
- All material changes require actor, reason, timestamp, provenance, and audit record.

## 8. Storage and transactions
Current mode is read-only/in-memory catalog. Before persistence is enabled, define database schema, unique constraints, transaction boundaries, optimistic concurrency, event outbox, migrations, backup/restore, retention/deletion, encryption, and disaster recovery. No manager may silently write to storage.

## 9. Validation contract
Validate types, required fields, identifier formats, referential integrity, supported predicates, domain/range constraints, directionality, temporal intervals, jurisdiction, consent/legal-basis references, evidence sufficiency, lifecycle transitions, and duplicate/conflict rules. Return structured violations with stable codes; validation does not verify truth.

## 10. Standards and vocabulary
Use RDF/OWL/SHACL/JSON-LD/PROV-O and Schema.org only where they fit the model. Distinguish normative standards, community vocabularies, local law, and project-defined terms. Every mapping has source, version, scope, mapping direction, and conformance status.

## 11. Acceptance gates
Structural: 36/36 inventories and package layout match.
Contract: schema, model, predicate and lifecycle tests pass.
Runtime: Python imports/tests and PHP lint/tests pass.
Governance: threat/privacy/legal review, evidence rules, stewardship and audit controls approved.
Production: persistence, authorization, observability, SLOs, backup/restore, incident response and deployment controls verified.
