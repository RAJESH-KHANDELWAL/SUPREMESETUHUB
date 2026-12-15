# Friendship and social ties — CORE package

**Package:** `friendship_social_relationships_core_ecosystem`

This package owns the friendship and social ties relationship vocabulary.

## Predicates
- `friend_of`
- `close_friend_of`
- `social_contact_of`
- `introduced_by`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
