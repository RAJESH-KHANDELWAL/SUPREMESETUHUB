# GLOBAL AI API ECOSYSTEM

Google/AWS-style API provider catalogue, separate from CORE and ENGINE.

- `official_provider_inventory.json`: canonical 22-provider documentation baseline plus candidates.
- `catalog.py`: validated catalogue loaded from the JSON source of truth.
- `manager.py` / `manager.php`: metadata-only Python and PHP managers.
- `registry_service.py`: bridge to the runtime AI provider registry and adapter metadata.
- `service.py`: provider, capability, service, tool and integration catalogue.
- `routes.py`: FastAPI read-only routes.
- `schemas.py`: request/response contracts.
- `tests/test_official_provider_inventory.py`: uniqueness and readiness tests.
- `<provider>_ai_api_ecosystem/`: provider package boundaries.

See `GLOBAL_AI_API_OFFICIAL_INVENTORY.md` for provider IDs, provider types, source policy and readiness semantics. The baseline is curated, not a universal exhaustive count. All providers remain NOT_CONFIGURED; live connections verified: 0; runtime execution disabled. Never commit API keys or tokens.
