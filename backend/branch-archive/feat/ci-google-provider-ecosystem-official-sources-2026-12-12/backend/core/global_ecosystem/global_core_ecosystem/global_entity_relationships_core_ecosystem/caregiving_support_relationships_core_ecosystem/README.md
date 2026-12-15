# Caregiving and support — CORE package

**Package:** `caregiving_support_relationships_core_ecosystem`

This package owns the caregiving and support relationship vocabulary.

## Predicates
- `cares_for`
- `receives_care_from`
- `supports`
- `caregiving_authorized_by`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
