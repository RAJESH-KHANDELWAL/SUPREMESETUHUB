# GLOBAL AI API ECOSYSTEM — official provider inventory

`official_provider_inventory.json` is the canonical source of truth; Python catalogue, manager and provider package facades read the same records.

## Curated official documentation baseline

**31 provider/platform records** are currently catalogued across distinct classes:

- Direct model APIs: OpenAI, Anthropic, Google Gemini, Cohere, Mistral, DeepSeek, xAI, Alibaba Cloud Model Studio/Qwen, Sarvam and Krutrim.
- Cloud and enterprise model platforms: Amazon Bedrock, Microsoft Foundry/Azure AI, IBM watsonx.ai, Oracle OCI Generative AI and Volcano Engine Ark/Doubao.
- Language and regional AI platforms: BHASHINI.
- Model hub and inference platforms: Hugging Face Inference Providers, Groq, NVIDIA NIM, Cerebras Inference and Fireworks AI.
- Edge inference and model hosting: Cloudflare Workers AI and Replicate.
- Model gateways: OpenRouter.
- Specialist APIs: Moonshot AI/Kimi, Runway, Stability AI, ElevenLabs, Adobe Firefly Services, Black Forest Labs and Perplexity.

The 31 records are a curated, source-backed documentation baseline, not a universal exhaustive list of all AI APIs. Each record has a canonical ID, provider type, official documentation URL, package path and evidence status. Candidate providers remain separate until exact API scope and lifecycle status are reviewed. Frameworks, datasets and model families belong in CORE; they are not automatically API vendors.

## Readiness and security

All 31 records remain `NOT_CONFIGURED`; live connections verified: **0**; API transports implemented by this catalogue: **0**; runtime execution enabled: **false**. Documentation does not prove credentials, account entitlement, deployed adapters or live availability. Keep secrets out of source; resolve them only in the API security boundary. Enforce tenant authorization, least privilege, timeouts, bounded retries, rate limits, audit, privacy and cost controls.

Legacy adjacent payment, advertising, creator/content and adult-content folders are excluded from canonical provider counts and retained for separate review.
