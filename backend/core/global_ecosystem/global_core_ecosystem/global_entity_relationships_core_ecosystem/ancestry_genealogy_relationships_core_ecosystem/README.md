# Ancestry and genealogy — CORE package

**Package:** `ancestry_genealogy_relationships_core_ecosystem`

This package owns the ancestry and genealogy relationship vocabulary.

## Predicates
- `ancestor_of`
- `descendant_of`
- `lineage_of`
- `genealogically_related_to`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
