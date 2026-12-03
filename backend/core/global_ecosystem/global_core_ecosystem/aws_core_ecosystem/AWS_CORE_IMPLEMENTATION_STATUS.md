# AWS Core Implementation Status

## Canonical architecture

- Provider root: metadata-only AWS Core control plane.
- Canonical Python entry point: `AwsCoreManager` via `get_manager()`.
- PHP interoperability facade: `manager.php` backed by `php/AwsCoreContract.php`.
- Root services: provider catalog, contracts, policy, product catalog, domain catalog/runtime, module service, orchestrator and status facade.
- Service families: 16 registered from the repository's AWS API Ecosystem catalog; each family package delegates to its existing family service.
- Domain taxonomy: 13 AWS-specific domains with individual package managers and offering inventory.
- Shared support packages: 11 standardized `aws_shared_<capability>_core_ecosystem` packages.
- Product/domain index: `product_ecosystem_index.json`.
- Alignment and regression tests: `test_google_core_alignment.py` and `tests/test_catalog.py`.

## Security and policy boundaries

- Account context validates a 12-digit AWS account ID, AWS region shape, tenant and actor identifiers.
- Optional IAM/STS principal ARN must be well-formed and belong to the supplied AWS account.
- Credential references accept approved secret-manager or workload-identity reference types only; raw credential material is not a Core contract.
- Capability checks reject disabled modules and unregistered capabilities.
- Public module summaries use an explicit allow-list to prevent arbitrary metadata or credential-like fields from leaking.
- Core policy checks are metadata guardrails only; AWS IAM, resource policies, application authorization and audit enforcement remain mandatory in the API/application layers.

## Readiness

- All 16 families remain `CORE_CATALOG_ONLY`.
- API availability is unverified (`null`).
- Live AWS connections verified: 0.
- Credentials stored in Core: 0.
- AWS API calls performed by Core: 0.

These values describe catalog/control-plane state only. They do not establish AWS account authorization, regional service availability, deployed adapter readiness or production connectivity. Test files have been updated; CI execution and passing status must be verified separately.

## 2026-11-30 parity update

- AWS API provider root and all 16 API family packages now have Python and PHP manager entry points.
- All 16 Core service-family packages now have PHP manager parity alongside their existing Python managers.
- All 11 shared Core support packages now have Python and PHP manager entry points.
- A dated snapshot of 269 named entries from the official AWS General Reference service endpoints and quotas index is maintained at `backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem/aws_official_service_inventory.json`.
- A dedicated workflow validates inventory, Python manager imports/contracts and PHP syntax. Passing CI remains a separate verification requirement.


## Official catalog reconciliation — 2026-11-30

- Captured 203 named entries across 25 categories from AWS Documentation Overview in the API provider's `aws_official_documentation_inventory.json`.
- AWS homepage states “over 240” services; this is not an exact catalogue count.
- Product-directory membership is not yet individually verified for all 203 documentation entries.
- API/SDK status remains `NOT_VERIFIED` until checked against AWS official API and SDK references.
- The existing 16 Core/API service-family packages are not equivalent to one package per AWS product. Product-level Core/API parity remains pending; no placeholder integrations are counted as implemented.
