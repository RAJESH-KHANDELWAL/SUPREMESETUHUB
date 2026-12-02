# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

CORE is the canonical semantic and governance control plane for source-aware entity and relationship assertions. It defines meaning, identity, temporal interpretation, provenance, authority mapping, jurisdiction and validation. It is not a global government register and does not claim that one official universal list of all entities or relationships exists.

## Architecture entry points
- `ARCHITECTURE.md` and `architecture/MASTER_ARCHITECTURE.md`: master system design and responsibility boundaries.
- `architecture/architecture_manifest.json`: machine-readable architecture layer map.
- `taxonomy/catalog.json`: taxonomy index.
- `taxonomy/domain_families/catalog.json`: project domain-family partitions.
- `taxonomy/entity_classes/catalog.json`: project entity-class draft.
- `taxonomy/relationship_predicates/catalog.json`: project relationship-predicate draft.
- `sources/official_authorities/catalog.json`: source authorities and official documentation.
- `standards/catalog.json`: standards and technical specifications reference catalog.

## Taxonomy is not a 36-folder limit
The pre-existing subject directories remain useful project subject areas, but they are not the complete entity universe and are not a universal official taxonomy. The new taxonomy is extensible and separates:
1. domain families — broad subject partitions;
2. entity classes — kinds of things that can be identified;
3. relationship predicates — typed assertions between entities;
4. official classifications — jurisdictional or domain standards mapped by source and version.

The initial project taxonomy is a draft foundation. Its labels and semantics require review. Do not represent project-defined classes or predicates as official UN, ISO, W3C or government classifications.

## Authority/source research register
The source register separates government registries, international identifier authorities, statistical classification authorities, standards bodies, open-data portals, commercial aggregators and community-maintained knowledge graphs. It includes first-party references for GLEIF, Companies House, SEC EDGAR, India MCA/CDM and OGD, MoSPI NIC-2025, UNSD ISIC Rev.5, ACRA Singapore, ASIC Australia, Corporations Canada, EU BRIS, OpenCorporates, LSEG PermID, Wikidata, Open Ownership BODS, W3C specifications and ISO identifier/legal-form standards.

The register is curated and non-exhaustive. API availability, official documentation or a source record does not prove a particular real-world relationship. Source records and individual relationship assertions must be independently evaluated.

## Canonical assertion model
A relationship assertion must carry a stable assertion ID, subject entity, predicate, object entity, qualifiers, valid time, transaction time, jurisdiction, evidence references, provenance, review state and access policy. Names are labels, not stable identifiers. External identifiers are namespace- and issuer-qualified. Ambiguous identity matches must remain separate candidates rather than being silently merged.

## Architecture packages
- `identity/`: identifiers and resolution.
- `graph/`: assertion and graph semantics.
- `provenance/`: evidence and lineage.
- `governance/`: privacy, purpose, consent, retention and stewardship.
- `jurisdiction/`: territorial scope and legal-form mapping.
- `lifecycle/`: temporal and state transitions.
- `validation/`: schema, graph and policy conformance.
- `quality/`: duplicate and conflict reconciliation.
- `sources/` and `standards/`: authority and specification registries.

## Existing root control-plane modules
`catalog.py`, `registry.py`, `models.py`, `policy.py`, `manager.py`, `service.py` and `orchestrator.py` remain the existing root-level foundation. The new package structure organizes the next stage; it does not imply that every capability is already implemented.

## Implementation boundary
No production graph persistence, unrestricted write API, live source adapter, automatic identity merge or real-world relationship verification is enabled by this architecture change. Manager files expose contract/catalog status only. Production readiness requires the acceptance gates in `architecture/MASTER_ARCHITECTURE.md`.

## Sensitive and personal relationships
Apply lawful purpose, data minimization, least privilege, jurisdictional review, retention limits, consent where required and safety controls. Do not infer sensitive personal attributes or private relationships from names, group membership or public profile proximity.
