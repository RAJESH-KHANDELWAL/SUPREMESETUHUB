# GLOBAL AI CORE — official inventory and coverage standard

## Authority and scope

The runtime provider registry is authoritative for registered runtime identities. The dated official source registry in `official_ai_source_registry.json` records a curated baseline of AI platforms with official API/developer documentation. These are two different inventories and must never be conflated.

This ecosystem covers AI foundations, model families, language, perception, generation, agents, retrieval, data, training, inference, compute, operations, safety, research and applied industry domains. The domain taxonomy is an extensible classification, not a claim that a standards body publishes one universal AI-domain list.

## Classification dimensions

Every catalog record should preserve:
- canonical provider/model/framework identity;
- entity kind (provider, model family, framework, infrastructure, research project, or applied solution);
- primary and secondary domains;
- modality and capability metadata;
- official documentation/source evidence;
- lifecycle and integration status;
- canonical package path and compatibility aliases.

A model family or orchestration framework is not automatically an API provider. An official documentation page is not proof of a live adapter. Core remains metadata-only and must not perform authentication, network transport, inference or persistence.

## Domain taxonomy

The machine-readable taxonomy is in `domain_catalog.py` and exposes 40 domains through the public Core manager. Domains include Bharat/Indic AI, foundation and open models, NLP, vision/document AI, speech/audio, multimodal, image/video/music generation, coding, agents, RAG/search, embeddings, data, training, inference, compute, edge/robotics, MLOps, evaluation, safety/governance, research, healthcare, finance, education, agriculture, climate, industry, enterprise, legal/public sector, cybersecurity, geospatial, commerce, mobility, construction/real estate, media/gaming, workforce and digital twins.

## Verification gates

1. Canonical ID is unique and resolves to the runtime registry or a separately declared API-only record.
2. Official source URL is recorded for provider claims.
3. Package path is real and importable; aliases resolve to one canonical identity.
4. Provider kind is explicit; frameworks and model families are not counted as hosted API vendors.
5. Status values distinguish catalog-only, scaffold, configured, connection-verified and deprecated.
6. Tests reconcile provider counts, domain coverage, duplicate IDs and alias targets.
7. Live status requires deployment-level authentication and provider smoke tests owned by API/operations.

## Security and ownership

Core stores metadata and opaque secret references only. Secret material, API keys, OAuth tokens and private keys belong in the API/security boundary. Core does not execute model calls. Destructive or sensitive operations require explicit authorization and audit at the owning application/API layer.
