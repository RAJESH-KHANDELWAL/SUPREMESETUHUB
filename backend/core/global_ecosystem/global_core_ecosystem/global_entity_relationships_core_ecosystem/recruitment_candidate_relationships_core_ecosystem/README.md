# Recruitment and candidate relationships — CORE package

**Package:** `recruitment_candidate_relationships_core_ecosystem`

This package owns the recruitment and candidate relationships relationship vocabulary.

## Predicates
- `recruits`
- `candidate_of`
- `referred_candidate_to`
- `interviewed_by`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
