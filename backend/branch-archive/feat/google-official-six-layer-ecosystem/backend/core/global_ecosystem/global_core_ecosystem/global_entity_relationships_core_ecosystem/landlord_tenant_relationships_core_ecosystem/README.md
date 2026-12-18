# Landlord and tenant relationships — CORE package

**Package:** `landlord_tenant_relationships_core_ecosystem`

This package owns the landlord and tenant relationships relationship vocabulary.

## Predicates
- `landlord_of`
- `tenant_of`
- `leases_property_to`
- `rents_property_from`

## Files
- `manager.py` — Python contract/semantics manager.
- `manager.php` — PHP contract/semantics manager.
- `README.md` — scope and usage boundary.

## Boundaries
- A structurally valid edge is not proof that a real-world relationship exists.
- Identity, authority, consent, legal status, evidence quality, and jurisdiction-specific rules require separate verification.
- This package does not create records, call external providers, or persist data.
