# GLOBAL ENTITY RELATIONSHIPS CORE — Architecture Foundation

The CORE master specification is `MASTER_ARCHITECTURE.md`; the machine-readable responsibility map is `architecture_manifest.json`.

## Canonical taxonomy source of truth
- Entity classes: `taxonomy/entity_classes/catalog.json` — 279 project-defined draft classes.
- Relationship predicates: `taxonomy/relationship_predicates/catalog.json` — 177 project-defined draft predicates.
- Domain families: `taxonomy/domain_families/catalog.json` — 32 project-defined domain families.
- Classification crosswalks: `taxonomy/classification_mappings/catalog.json`.
- Official authorities and data sources: `sources/official_authorities/catalog.json` — 23 curated records, not exhaustive.
- Jurisdiction coverage: `jurisdiction/registry_coverage/catalog.json`.

These counts describe the current repository snapshot, not the full universe of entities or relationships and not official universal classifications. Project terms remain draft until reviewed. All relationship assertions default to `UNVERIFIED`.

## Compatibility managers
`architecture/entity_model/` and `architecture/relationship_model/` are compatibility facades over the canonical taxonomy JSON files. They must not maintain independent hard-coded copies. Python and PHP managers read the same source-of-truth catalogs.

## Architecture layers
The 20 declared CORE layers separate ontology, identity, graph semantics, provenance/evidence, governance, jurisdiction, lifecycle, validation/conformance, data quality, interoperability, versioning, authority registry, discovery, audit and operations.

## Runtime boundary
Architecture and taxonomy managers are read-only metadata interfaces. They do not enable persistence, write APIs, provider integrations, automatic identity merging, legal verification or production deployment.
