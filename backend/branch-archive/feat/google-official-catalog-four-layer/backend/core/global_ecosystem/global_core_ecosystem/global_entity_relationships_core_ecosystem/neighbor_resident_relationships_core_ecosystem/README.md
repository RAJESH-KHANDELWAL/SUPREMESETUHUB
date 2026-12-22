# Neighbor and residential ties — CORE package

**Package:** `neighbor_resident_relationships_core_ecosystem`

This package owns the neighbor and residential ties relationship vocabulary.

## Predicates
- `neighbor_of`
- `co_resident_with`
- `former_neighbor_of`
- `resident_in`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
