# Sibling and family ties — CORE package

**Package:** `sibling_family_relationships_core_ecosystem`

This package owns the sibling and family ties relationship vocabulary.

## Predicates
- `sibling_of`
- `half_sibling_of`
- `step_sibling_of`
- `foster_sibling_of`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
