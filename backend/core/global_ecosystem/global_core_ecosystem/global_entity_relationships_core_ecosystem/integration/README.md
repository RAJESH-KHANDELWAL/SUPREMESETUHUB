# CORE Integration Boundary

CORE is authoritative inside this repository for relationship predicate semantics and metadata policy. The API is a read-only transport/query layer.

## CORE responsibilities

- Maintain the canonical predicate allowlist and verification-state vocabulary.
- Validate required identifiers, reject self-edges, and validate evidence URL syntax.
- Require evidence URLs when a record is marked `VERIFIED`.
- Keep provenance and verification status attached to every returned record.

## API responsibilities

- Validate request filters and translate CORE validation failures into stable HTTP responses.
- Read from the configured local registry without mutating CORE data.
- Report registry state honestly; an empty registry is not a live integration failure.

## Non-claims

This contract does not establish a live API-to-CORE runtime call, external data source, persistence layer, or real-world verification. Those require separate implementation and tests.
