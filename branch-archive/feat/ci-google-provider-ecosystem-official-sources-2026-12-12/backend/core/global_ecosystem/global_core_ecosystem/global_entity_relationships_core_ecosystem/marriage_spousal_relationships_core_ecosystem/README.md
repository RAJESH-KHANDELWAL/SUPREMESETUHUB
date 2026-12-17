# Marriage and spousal relationships — CORE package

**Package:** `marriage_spousal_relationships_core_ecosystem`

This package owns the marriage and spousal relationships relationship vocabulary.

## Predicates
- `spouse_of`
- `married_to`
- `separated_from`
- `annulled_marriage_with`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
