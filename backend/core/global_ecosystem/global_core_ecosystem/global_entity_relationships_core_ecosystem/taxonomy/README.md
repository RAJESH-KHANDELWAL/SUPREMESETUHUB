# CORE Taxonomy Root

The authoritative project taxonomy entry point. Project-defined concepts are kept separate from official classifications and standards.

## Catalogs
- `domain_families/catalog.json` — 32 project domain families.
- `entity_classes/catalog.json` — 279 project-defined draft entity classes.
- `relationship_predicates/catalog.json` — 177 project-defined draft relationship predicates.
- `classification_mappings/catalog.json` — 12 source-backed classification crosswalk references.

## Quality and review
The current quality findings are recorded in `../quality/catalog.json`. The catalog is explicit that entity definitions still need semantic authoring, predicate domain/range constraints are not reviewed, 20 qualifier schemas are missing, and `has_parent` has an unresolved inverse mapping.

These are draft project catalogs, not an official universal taxonomy. Every real-world relationship assertion remains `UNVERIFIED` until independently supported by evidence and review.
