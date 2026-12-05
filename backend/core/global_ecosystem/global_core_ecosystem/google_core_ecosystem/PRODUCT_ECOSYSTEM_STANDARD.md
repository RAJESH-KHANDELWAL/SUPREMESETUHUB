# Google Product Core Ecosystem Standard

## Purpose

The Google CORE root owns provider-level identity, canonical product registration, taxonomy, capability metadata, lifecycle, policy and readiness. It does not implement Google API transport, OAuth token exchange, database writes, Cloud provisioning or user interfaces.

## Product folder layout

Every verified product or independently documented service gets one direct-child package:

`google_<product_slug>_core_ecosystem/`

**No nested directories are allowed inside a product package.** All package files must sit directly inside that product folder. Use descriptive flat names such as:

- `manager.py`
- `manager.php`
- `README.md`
- `product_manifest.json`
- `contracts.py`
- `authentication_contract.php`
- `capabilities_catalog.py`
- `events_contracts.py`
- `lifecycle_state.py`
- `models_product_model.py`
- `schemas_product_schema.py`
- `security_policy.py`
- `services_core_service.py`
- `test_manifest_contracts.py`

Only include files that are meaningful for that product. Do not add empty placeholders or generic claims of implemented functionality.

## Required manager files

Every verified product package must contain both `manager.py` and `manager.php`. Both managers must expose consistent product identity, manifest version, capability metadata and readiness status where those fields are part of the package contract. They must not imply a live connection unless a separately implemented and tested runtime integration proves it.

## Classification before folder creation

A name is not automatically a product. Record its entity type before creating or retaining a package:

- Product
- Service
- Platform
- Product family/category
- API
- SDK/library/package
- Developer tool
- Feature/capability
- Shared/internal repository component
- Legacy/renamed/retired offering
- Duplicate/alias
- Unknown / pending evidence

Only an independently identifiable Google product or service should receive its own product package. APIs, SDKs, features and versions belong in the appropriate catalogue or technical layer unless official evidence establishes a separately managed product.

## Evidence requirements

Each package must record canonical display name and stable ID, entity type and parent/family, official source URL(s), page title and retrieval date, availability and lifecycle status, API/SDK references where officially documented, geography/eligibility constraints where documented, verification status and unresolved questions.

Do not infer API availability from a product page. Do not treat a directory listing as evidence of an executable integration.

## Flattening and migration

1. Inventory every file and nested directory before moving anything.
2. Preserve source content and behavior; rename files to avoid collisions.
3. Update every relative import and path reference.
4. Keep tests discoverable by the test runner (for pytest, use `test_*.py`).
5. Add migration/contract tests for product identity, manifest parsing, readiness and safety boundaries.
6. Verify the package has zero nested directories after the change.
7. Compare the changed package against official evidence and run focused tests.
8. Do not mix unrelated product folders or unrelated PHP/Python fixes into the product PR.

## Layer boundaries

- CORE: identity, taxonomy, metadata, contracts, lifecycle and policy.
- API: API contracts, OAuth and transport adapters.
- DATABASE: database access and query/data models.
- STORAGE: durable files, objects, snapshots and backups.
- ENGINE: execution and processing.
- SERVER: deployment, hosting, networking and observability.
- CLOUD: Google Cloud infrastructure and product-specific cloud operations.

These are repository-defined boundaries, not Google's published internal architecture.

## Security and capability rules

Never store credentials, access tokens, refresh tokens or private keys in CORE manifests. Default live connection state to false. Separate declared capabilities from implemented capabilities. Destructive or privileged actions require explicit authorization and consent in the appropriate execution layer. Product managers must be metadata-only unless an independently tested implementation is documented.

## Validation gates

A product PR is eligible for MASTER integration only when product entity classification and official sources are recorded; required manager files exist and agree on identity; the product folder contains no nested directories; imports and file references resolve; manifest and contract tests pass; changed Python and PHP files pass syntax checks; and no unrelated files are modified.

MASTER can merge to `main` only after all product PRs are integrated and the full required CI suite passes.
