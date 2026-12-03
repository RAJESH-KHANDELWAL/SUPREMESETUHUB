# API–CORE Integration Contract

This package documents the boundary between the read-only Entity Relationships API and the CORE taxonomy/policy layer.

## Request flow

1. The API accepts a lookup request and validates query parameters.
2. The API delegates relationship semantics and validation to CORE-owned contracts; it must not invent relationship types.
3. The API returns only records available in its configured local read-only registry.
4. Every relationship response preserves provenance fields and verification status.

## Required safeguards

- `VERIFIED` records require at least one absolute HTTP(S) evidence URL.
- A directory entry, name match, or catalog membership is not evidence of a real-world relationship.
- No write, authentication, provider call, or live verification is implied by this contract.
- Unknown relationship predicates must fail closed with a client validation error.

The machine-readable contract is `contract.json`. This package describes an integration boundary; it does not claim a deployed live connection.
