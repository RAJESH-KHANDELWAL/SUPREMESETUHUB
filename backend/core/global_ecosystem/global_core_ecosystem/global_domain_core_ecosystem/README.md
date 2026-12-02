# GLOBAL DOMAIN CORE ECOSYSTEM

Canonical name: **GLOBAL DOMAIN CORE ECOSYSTEM**  
ID: `GLOBAL-DOMAIN-CORE-ECOSYSTEM`  
Parent: `GLOBAL-CORE-ECOSYSTEM`

## Canonical JSON inventory

- `provider_directory_registry.json` is the machine-readable source of record for the CORE provider directory.
- The registry defines **70 canonical provider references** across **18 capability categories**.
- It records each provider ID, display name, category, package path, documentation-reference status, implementation status, and connection/credential state.
- `DOMAIN_PROVIDER_INVENTORY.md` is the human-readable companion inventory. The JSON registry is authoritative when counts or provider membership are checked.

## Provider package structure

Each of the 70 canonical providers has its own `<provider>_domain_core_ecosystem` package. Each provider package contains the 10 standard CORE modules:

`authentication`, `capabilities`, `docs`, `events`, `lifecycle`, `models`, `schemas`, `security`, `services`, and `tests`.

Every module contains `module.json` plus Python and PHP manager files. Each provider package also contains root-level Python/PHP managers and a README. The eight additional root directories are category/support packages; they are not additional canonical providers.

## Root-level ecosystem components

- `provider_directory_registry.json`: canonical provider inventory and package mapping.
- `provider_registry.py`, `provider_catalog.py`, `product_catalog.py`, and `domain_catalog.py`: provider and domain catalog logic.
- `contracts.py`, `policy.py`, `module_service.py`, `service.py`, and `orchestrator.py`: metadata contracts and read-only orchestration.
- `domain_runtime.py`, `manager.py`, and `manager.php`: ecosystem runtime and manager facades.
- `test_global_domain_core.py` and `test_global_domain_provider_contracts.py`: structural and metadata contract tests.

## Separation of CORE and API

CORE stores provider identity, capabilities, lifecycle, schemas, security metadata, and documentation references. The separate GLOBAL DOMAIN API ecosystem stores API-facing provider contracts and its own `official_api_registry.json`. A provider being present in CORE does not prove that it offers a public API or that an integration is configured.

## Operational safety

Provider registration and official-documentation pointers are catalog metadata only. Live credentials, network calls, DNS changes, domain registration/transfers/renewals, and certificate issuance are not enabled by this CORE catalog.
