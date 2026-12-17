# GLOBAL INTEGRATIONS API ECOSYSTEM

Provider-facing API boundary for catalog discovery, request validation, authentication orchestration and response normalization.

- Provider catalog hierarchy is organized by provider, then product/service domain.
- API packages must not store credentials or claim live integration without verified adapters and tests.
- Current Google service folders are catalog scaffolds; live connectors are not implemented by this change.
- CORE owns provider/domain metadata and policy; API owns HTTP and authenticated transport.
