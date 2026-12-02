# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

A read-only CORE control plane for canonical entity references, relationship taxonomy, provenance metadata, verification states and policy validation. CORE defines semantic meaning, identity, temporal interpretation, evidence, source authority, jurisdiction and governance. It is not a government register and does not claim one universal official list of every entity and relationship exists.

## Existing subject taxonomy
The repository's 36 child category folders remain useful project subject areas; they are not the complete entity universe or an official universal taxonomy. The data/ and tests/ directories are infrastructure. The new taxonomy is extensible and separates domain families, entity classes, relationship predicates and official classifications.

## Master architecture
- `ARCHITECTURE.md`: existing control-plane summary.
- `architecture/MASTER_ARCHITECTURE.md`: expanded architecture and responsibility boundaries.
- `architecture/architecture_manifest.json`: machine-readable architecture layer map.
- `taxonomy/catalog.json`: taxonomy index.
- `taxonomy/domain_families/catalog.json`: project domain-family partitions.
- `taxonomy/entity_classes/catalog.json`: project entity-class draft.
- `taxonomy/relationship_predicates/catalog.json`: project relationship-predicate draft.
- `taxonomy/classification_mappings/catalog.json`: version-aware crosswalk references to official standards and national classifications.
- `identity/identifier_namespaces/catalog.json`: issuer- and jurisdiction-qualified identifier namespaces.
- `jurisdiction/registry_coverage/catalog.json`: declared geographic coverage and limitations of known registry sources.

## Official standards and source registers
- `standards/catalog.json`: fourteen curated technical standards, policies and API design references, linked to the source registry.
- `sources/official_authorities/catalog.json`: government registries, international identifier authorities, statistical classification authorities, open-data portals, standards bodies, aggregators and community knowledge graphs.
- New `standards/catalog.json`: standards and technical specification references.
- Existing `global_entity_relationships_official_source_inventory.json`: curated initial source snapshot.

The new source register includes first-party references for GLEIF, UK Companies House, SEC EDGAR, India MCA/CDM and OGD, MoSPI NIC-2025, UNSD ISIC Rev.5, ACRA Singapore, ASIC Australia, Corporations Canada, EU BRIS, OpenCorporates, LSEG PermID, Wikidata, Open Ownership BODS, W3C specifications and ISO identifier/legal-form standards. The register is curated and non-exhaustive. Different source classes are not interchangeable.

## Taxonomy policy
Project-defined classes and predicates must not be represented as official UN, ISO, W3C or government classifications. The initial project catalogs are drafts and require definition, scope, semantic review and versioning. Official classifications are mapped by source and version.

## Canonical assertion model
A relationship assertion must carry a stable assertion ID, subject entity, predicate, object entity, qualifiers, valid time, transaction time, jurisdiction, evidence references, provenance, review state and access policy. Names are labels, not stable identifiers. External identifiers are namespace- and issuer-qualified. Ambiguous identity matches remain separate candidates rather than being silently merged.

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

Existing root modules `catalog.py`, `registry.py`, `models.py`, `policy.py`, `manager.py`, `service.py` and `orchestrator.py` remain in place.

## Master catalog alignment
Reference: `backend/GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json` (GLOBAL_TO_SUPREME_MASTER_ECOSYSTEM), target 2,468 unique entries. This master catalog is referenced only; CORE does not copy, fabricate or mutate its entries.

## Scope, privacy and safety
No production graph persistence, unrestricted write API, live source adapter, automatic identity merge or real-world relationship verification is enabled by this architecture change. A source URL and a VERIFIED label are evidence metadata, not independent verification. Apply lawful purpose, data minimization, least privilege, jurisdictional review, retention limits, consent where required and safety controls. Do not infer sensitive personal attributes or private relationships from names, group membership or public profile proximity.


## Taxonomy quality status
The current machine-readable quality audit is `quality/catalog.json`. It records open review work rather than presenting the draft taxonomy as complete: 279 entity definitions need semantic authoring, 177 predicates need domain/range review, 20 qualifier schemas are missing, and the inverse for `has_parent` remains unresolved. These gaps must be closed before production writes or verified claims are enabled.
