# GLOBAL AI API ECOSYSTEM

Google/AWS-style API provider catalogue, separate from CORE and ENGINE.

- `official_provider_inventory.json`: canonical 31-provider official-documentation baseline plus separately tracked candidates.
- `catalog.py`: validated catalogue loaded from the JSON source of truth.
- `manager.py` / `manager.php`: metadata-only Python and PHP managers.
- `registry_service.py`: bridge to the runtime AI provider registry and adapter metadata.
- `service.py`: provider, capability, service, tool and integration catalogue.
- `routes.py`: FastAPI read-only routes.
- `schemas.py`: request/response contracts.
- `tests/test_official_provider_inventory.py`: uniqueness and readiness tests.
- `<provider>_ai_api_ecosystem/`: provider package boundaries.

See `GLOBAL_AI_API_OFFICIAL_INVENTORY.md` for provider IDs, provider types, source policy and readiness semantics. The baseline contains 31 provider/platform records across direct model APIs, cloud model platforms, inference platforms, media/speech APIs and gateways. It is curated, not a universal exhaustive count. All 31 provider records remain NOT_CONFIGURED; live connections verified: 0; API transport implemented by this catalogue: 0; runtime execution disabled. Never commit API keys or tokens.


## Provider coverage expansion (2026-12-02)

The confirmed documentation baseline now also includes Moonshot AI/Kimi, Runway, Cerebras Inference, Stability AI, ElevenLabs, Adobe Firefly Services, Black Forest Labs, Volcano Engine Ark/Doubao and Perplexity. Each has a dedicated metadata-only Python/PHP provider package. Their official docs establish published interfaces, not configured transport or live connectivity. Candidates requiring API-scope or lifecycle review remain outside the confirmed count.


## Domain module architecture (2026-12-02)

All 43 API domain packages now have a `modules/` directory with paired `manager.py` and `manager.php` files. Each exposes eight API module contracts: providers, authentication, clients, endpoints, adapters, schemas, rate limits and webhooks. All provider mappings, endpoint catalogues, clients, adapters and live connections remain unconfigured until verified against first-party provider documentation and tested. These are contract/discovery managers, not live API integrations. See `domain_registry.json` for the per-domain module inventory.


Each of the 43 API domain packages contains a `modules/` layer with eight physical submodule directories. Every submodule has paired Python/PHP managers and a `module.json` contract catalog. Provider mappings, endpoints, authentication, adapters and live connections remain unconfigured until individually verified and implemented.
