# Divorce and separation — CORE package

**Package:** `divorce_separation_relationships_core_ecosystem`

This package owns the divorce and separation relationship vocabulary.

## Predicates
- `divorced_from`
- `legally_separated_from`
- `former_spouse_of`
- `co_parent_with`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
