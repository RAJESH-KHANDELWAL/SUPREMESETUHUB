# Global Entity Relationships API — Architecture Foundation

This is the cross-domain architecture layer. It complements, and does not replace, the existing 36 category packages and 36 domain packages.

## Architecture layers

1. **Entity model** (`entity_model/`) — Canonical entity identity, types, identifiers, names, status, jurisdiction and source attribution.
2. **Relationship model** (`relationship_model/`) — Directed/symmetric predicates, inverse, cardinality, temporal scope, qualifiers and evidence.
3. **Governance and controls** (`governance/`) — Consent, lawful basis, access control, retention, audit, correction, dispute and redaction.
4. **Standards interoperability** (`standards/`) — Standards registry, mapping status, versions, source URLs and conformance boundaries.
5. **Jurisdiction and legal scope** (`jurisdiction/`) — Global, national, state/province and local scope; applicability and effective dates.
6. **Validation and quality** (`validation/`) — Identity resolution, duplicate detection, graph integrity, evidence sufficiency and temporal checks.

## Canonical entity model

The initial reference inventory defines 89 entity classes. It covers people, organizations, legal entities, public bodies, family/social groupings, assets, contracts, finance, education, health, employment, property, commerce, technology, provenance, events and governance.

## Canonical relationship vocabulary

The initial reference inventory defines 120 predicates. Each predicate is described by directionality, symmetry, domain family and inverse predicate. The list is an extensible project vocabulary, not a claim of official global completeness.

## Assertion contract

Every real-world relationship assertion must carry: stable relationship ID; source and target entity IDs; predicate; valid-time interval; jurisdiction; assertion source; evidence references; verification state; confidence/quality metadata; created/updated timestamps; and correction/supersession history. A taxonomy definition is not itself proof that a relationship exists.

## Safety and correctness

- Do not infer sensitive personal relationships or expose private data.
- Keep unverified assertions explicitly UNVERIFIED.
- Do not label a relationship VERIFIED without traceable evidence and an accountable verification process.
- Model direct and ultimate ownership separately; do not equate ownership, control, management and beneficial ownership.
- Keep legal applicability jurisdiction-specific and time-bounded.
- Distinguish official standards, community vocabularies, project-defined terms and local extensions.
- API and CORE metadata managers are read-only until persistence, authentication, authorization, consent and audit controls are implemented and tested.

## Ecosystem role

API foundation metadata only. No production endpoint, live registry integration, persistent graph database, identity proofing or legal verification is claimed by these files.


## Expanded architecture map

This foundation now has 24 declared responsibility layers: the six original entity, relationship, governance, jurisdiction, standards, and validation layers plus authentication, authorization, access control, consent, provenance, registry, discovery, integration, persistence, lifecycle, monitoring, observability, interoperability, documentation, rate limiting, audit, policy, and identity resolution.

See [MASTER_ARCHITECTURE.md](MASTER_ARCHITECTURE.md) for API/CORE separation, ownership, data contracts, security boundaries, and acceptance gates. `architecture_manifest.json` is the machine-readable index. Architecture status is not equivalent to production implementation.
