# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

Read-only CORE control plane for canonical entity references, relationship taxonomy, provenance metadata and policy validation.

## Package layout

- `catalog.py`: root and implemented domain package entries.
- `registry.py`: deterministic in-memory category registry.
- `models.py`: typed metadata contract.
- `policy.py`: relationship and evidence validation.
- `manager.py`: status, category inventory and policy entry point.
- `service.py`: application-facing read-only facade.
- `orchestrator.py`: discovery and health coordination.
- `integration/contract.json`: API-to-CORE policy ownership and integration contract.
- `official_global_inventory/global_relationships_master_inventory.json`: project-curated master inventory covering 49 relationship domains.
- `coverage_areas/`: area-specific semantic contracts for the 301 master-inventory coverage areas.
- `data/`, `test/`: standards references, registries and tests.

## Folder-count status — corrected

The previous documentation counted recursive directories (including nested folders under `coverage_matrix/`) and incorrectly described that recursive count as satisfying the direct-child-folder requirement.

At the audited `main` revision `83cc7e79be8915f71092de0d0c4e9f443c80668c`:

- **48 direct child directories** are visible immediately inside this CORE ecosystem root.
- **36** of those are named `*_ecosystem` category packages.
- This is **not** the requested minimum of 2,468 direct relationship-package folders.
- The earlier recursive snapshot is historical and must not be used as proof of the direct-folder target.

The 49-domain master inventory and 301 coverage areas are project-curated taxonomy inputs, not a universal official taxonomy. New direct packages must have distinct, documented relationship scopes; numbered or duplicate placeholder folders do not count as valid domain coverage.

## Coverage contracts and semantics

Coverage-area contracts specify canonical subject-predicate-object edges, relationship qualifiers, allowed bases, validation rules and interpretation boundaries. They are taxonomy specifications, not live relationship records or independent verification of real-world claims.

## Standards and predicate authority

- `data/official_semantic_standards_registry.json` records standards and jurisdictional sources with their authority types distinguished.
- RDF supplies a graph data model; OWL supplies ontology semantics; SKOS supports controlled taxonomies; SHACL supports graph validation; PROV-O supports provenance.
- Domain-specific relationship terms remain project-curated unless a relevant standard or jurisdictional source explicitly defines them.

## Scope

CORE manages taxonomy and validation only. It does not store relationship records, call provider APIs, authenticate users, run background jobs or independently confirm real-world ownership, affiliation, consent, licensing, employment or relationship claims. Validation is not proof of a real-world relationship.

## Safety

Minimize personal data; use lawful purpose, applicable consent, access controls and human review. Do not infer sensitive personal claims from catalog membership. Adult-related domains must remain lawful, consent-based and restricted to adults.
