# Global AI API domain package standard

Every domain has a matching API discovery package with `manager.py` and `manager.php`. These managers are metadata-only; they are not fake SDKs, endpoints or live adapters. Provider mappings require first-party API documentation and verified product scope. Credentials, transport, entitlements and live connectivity remain unconfigured until separately implemented and tested. Adult-only domains require age assurance, consent, rights and jurisdictional compliance; child sexual abuse material and non-consensual intimate imagery are prohibited and must be blocked and handled under applicable law.


## Per-domain API module managers

Each of the 43 API domain packages contains `modules/manager.py` and `modules/manager.php`. They expose eight API module contracts: providers, authentication, clients, endpoints, adapters, schemas, rate limits and webhooks. All module readiness states remain `NOT_CONFIGURED` until first-party provider mapping, implementation and tests are complete. These managers do not make network calls and do not imply live integrations.


Every API domain package also contains eight physical submodule directories under `modules/`: `providers/`, `authentication/`, `clients/`, `endpoints/`, `adapters/`, `schemas/`, `rate_limits/` and `webhooks/`. Each submodule contains `manager.py`, `manager.php` and `module.json`. API catalogs remain `NOT_CONFIGURED`; no provider transport, credentials, endpoint or live connection is implied.
