# GLOBAL INDIVIDUAL API ECOSYSTEM

**Canonical root:** `backend/api/global_ecosystem/global_api_ecosystem/global_individual_api_ecosystem/`  
**Matching Core:** `backend/core/global_ecosystem/global_core_ecosystem/global_individual_core_ecosystem/`

## Mission
A Google-style, product/domain-oriented API layer for individual-facing capabilities: identity and profile, access, communication, education, work, personal resources, privacy, safety, lawful adult-only services and regional service scopes.

## Domain parity
The API catalog registers 29 domain packages. Each API domain slug has a matching Core domain slug. The API-only helper directories `integrations/`, `services/` and `tools/` are shared API support areas, not additional domain packages.

## Architecture
- `catalog.py`: canonical API-side domain registry and API-to-Core path mapping.
- `manager.py`: stable API ecosystem entry point.
- `orchestrator.py`: read-only discovery and health metadata.
- `service.py`: status facade.
- `routes.py`, `schemas.py`: FastAPI router and response contracts.
- `policy.py`: metadata redaction and declared adult-safety checks.
- `manager.php`: PHP metadata facade equivalent to the Python manager.
- Domain folders: product/domain-specific API boundaries and documentation.
- `integrations/`, `services/`, `tools/`: shared support packages.

## Layer ownership
API owns request/response contracts, route boundaries, authentication/authorization integration points, consent-flow integration points, provider adapters and transport. Core owns domain taxonomy, metadata contracts, policy and capability/readiness decisions. Storage, database, background execution and UI remain separate layers.

## Safety and operational status
- Adult-oriented modules are for lawful consenting adults aged 18+ only.
- Declared age or consent values are not proof of identity, age or consent; real assurance requires separately implemented and reviewed controls.
- No live provider connection, OAuth flow, external API call, persistence, identity verification or production deployment is claimed by this catalog.
- Routes are metadata-only and must be mounted behind the application's authentication, authorization, rate-limit and audit controls before exposure.
- Do not place raw identity documents, passwords, tokens or payment-card data in catalog metadata.
