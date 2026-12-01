# COHERE CORE ECOSYSTEM

The existing provider root and shared architecture are preserved. This root separates official product inventory from legacy capability packages.

## Seven official Cohere products
| Product | Core package | Meaning |
|---|---|---|
| North | `cohere_north_core_ecosystem/` | Enterprise AI workspace |
| Compass | `cohere_compass_core_ecosystem/` | Search bundle: Embed + Rerank + Parse |
| Command | `cohere_command_core_ecosystem/` | Generative models |
| Embed | `cohere_embed_core_ecosystem/` | Embeddings |
| Rerank | `cohere_rerank_core_ecosystem/` | Relevance ranking |
| Parse | `cohere_parse_core_ecosystem/` | Document parsing and vision |
| Cohere Transcribe | `cohere_transcribe_core_ecosystem/` | Speech-to-text |

Aya is also represented in `cohere_aya_core_ecosystem/` as an additional model family, not as an eighth top-level product. Every newly added product package has Python and PHP metadata managers.

## Official inventory
- `cohere_official_catalog.json`, `.php`, `.py`: synchronized official snapshot, dated 2026-12-01.
- Existing root managers, contracts, domains, capability packages, shared modules and tests are retained.
- Product-to-endpoint relationships are recorded in the catalogue. North and Compass are not invented as separate HTTP endpoints.

All product managers are metadata-only; no live Cohere calls, credential checks or availability claims are made. Account and platform availability can differ.
