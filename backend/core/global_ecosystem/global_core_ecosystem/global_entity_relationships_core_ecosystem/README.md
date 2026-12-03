# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

Read-only CORE control plane for canonical entity references, relationship taxonomy, provenance metadata and policy validation.

## Package layout

- `catalog.py`: root and 38 implemented domain package entries.
- `registry.py`: deterministic in-memory category registry.
- `models.py`: typed metadata contract.
- `policy.py`: relationship and evidence validation.
- `manager.py`: status, category inventory and policy entry point.
- `service.py`: application-facing read-only facade.
- `orchestrator.py`: discovery and health coordination.
- `official_global_inventory/global_relationships_master_inventory.json`: project-curated master inventory covering 49 relationship domains and cross-cutting classification requirements.
- `coverage_areas/`: area-specific semantic contracts for all 301 master-inventory coverage areas.
- `data/`: standards source registry, predicate registry and master-catalog reference helpers.
- `test/`: CORE tests.
- `validate_structure_count.py`: recursive CORE-only file/folder counter and 2,468-entry target validator.
- `structure_inventory.json`: measured count snapshot for this revision.

The 38 package entries are an implementation inventory, not the limit of the relationship taxonomy. The 49-domain master inventory is a separate conceptual coverage inventory. Neither is claimed to be a single official universal taxonomy.

## Folder/file target

<badge>Target met</badge> The CORE ecosystem currently contains **2,705 combined file and directory entries** (1,884 files + 821 directories, including the ecosystem root), independently exceeding its minimum target of 2,468 by 237 entries. API entries are never included in the CORE count.

Run `python validate_structure_count.py` to recheck the current checkout. The validator fails if the CORE-only count falls below 2,468.

## Coverage contracts and semantics

Each of the 301 coverage-area folders has a dedicated semantic contract. These specify the canonical subject-predicate-object edge, relationship qualifiers, allowed bases, validation rules and interpretation boundaries. They are taxonomy specifications, not live relationship records or independent verification of real-world claims.

## Standards and predicate authority

- `data/official_semantic_standards_registry.json` records standards and jurisdictional sources with their authority types distinguished.
- RDF supplies a graph data model; OWL supplies ontology semantics; SKOS supports controlled taxonomies; SHACL supports graph validation; PROV-O supports provenance.
- Domain-specific relationship terms remain project-curated unless a relevant standard or jurisdictional source explicitly defines them.

## Master catalog alignment

Reference: `backend/GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json`. The CORE references this master catalog and does not copy or mutate its entries.

## Scope

CORE manages taxonomy and validation only. It does not store relationship records, call provider APIs, authenticate users, run background jobs or independently confirm real-world ownership, affiliation, consent, licensing, employment or relationship claims. Validation is not proof of a real-world relationship.

## Safety

Minimize personal data; use lawful purpose, applicable consent, access controls and human review. Do not infer sensitive personal claims from catalog membership. Adult-related domains must remain lawful, consent-based and restricted to adults.
