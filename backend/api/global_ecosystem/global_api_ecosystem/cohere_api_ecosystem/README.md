# COHERE API ECOSYSTEM

Canonical provider-owned API catalog for Cohere integrations in SUPREMESETUHUB.

## Official v2 endpoint inventory

The official Cohere v2 reference documents these top-level endpoints:

| API family | Method | Path | Official reference |
|---|---|---|---|
| Chat | POST | `/v2/chat` | https://docs.cohere.com/v2/reference/chat |
| Embed | POST | `/v2/embed` | https://docs.cohere.com/reference/embed |
| Rerank | POST | `/v2/rerank` | https://docs.cohere.com/reference/rerank |
| Parse | POST | `/v2/parse` | https://docs.cohere.com/v2/reference/parse |
| Audio Transcriptions | POST | `/v2/audio/transcriptions` | https://docs.cohere.com/reference/create-audio-transcription |

The older internal Classify and Tokenize packages are retained for compatibility, but are not counted as current top-level v2 endpoints in this official inventory.

## Provider model and product catalogue

The canonical official product/model snapshot is maintained in:

- CORE Python: `backend/core/global_ecosystem/global_core_ecosystem/cohere_core_ecosystem/cohere_official_catalog.py`
- CORE PHP: `backend/core/global_ecosystem/global_core_ecosystem/cohere_core_ecosystem/cohere_official_catalog.php`
- CORE JSON: `backend/core/global_ecosystem/global_core_ecosystem/cohere_core_ecosystem/cohere_official_catalog.json`

Sources: https://cohere.com/products and https://docs.cohere.com/docs/models

## API packages already present

- `cohere_command_api_ecosystem/`
- `cohere_embed_api_ecosystem/`
- `cohere_rerank_api_ecosystem/`
- `cohere_classify_api_ecosystem/` (legacy/internal compatibility)
- `cohere_tokenize_api_ecosystem/` (legacy/internal compatibility)

The new Parse and Audio Transcriptions endpoints are recorded in the official catalogue. Dedicated executable API adapters are not claimed by this metadata update.

## Configuration and security

The readiness adapter checks the server-side environment variable `COHERE_API_KEY`. Supply credentials only through deployment environment configuration or a managed secret store. Do not place keys in source code, browser storage, frontend variables or logs.

## Status semantics

This is a documentation/catalog update only. It does not make live Cohere API calls, validate credentials, or claim production connectivity. Keep `live_connection_verified: false` until an approved authenticated integration test succeeds.
