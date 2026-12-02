# GLOBAL AI API ECOSYSTEM — official provider inventory

`official_provider_inventory.json` is the canonical source of truth; Python catalogue and manager read the same records.

## Confirmed documentation baseline

22 platforms are recorded: direct model APIs (OpenAI, Anthropic, Google Gemini, Cohere, Mistral, DeepSeek, xAI, Alibaba Cloud Model Studio, Sarvam and Krutrim); cloud/enterprise platforms (Amazon Bedrock, Microsoft Foundry/Azure AI, IBM watsonx.ai and Oracle OCI Generative AI); BHASHINI language APIs; Hugging Face Inference Providers; inference platforms (Groq, NVIDIA NIM, Fireworks); Cloudflare Workers AI; Replicate; OpenRouter.

This is a curated documentation baseline, not a universal exhaustive list of every AI API. Candidate providers are tracked separately until current API scope is verified. Frameworks and model families belong in CORE; they are not automatically hosted API vendors.

All records remain NOT_CONFIGURED, live_connection_verified=false and api_transport_implemented=false. Documentation does not prove credentials, deployed adapters or live availability. Keep secrets out of source; resolve them only in the API security boundary. Enforce tenant authorization, least privilege, timeouts, bounded retries, rate limits, audit, privacy and cost controls.

Legacy adjacent payment, advertising, creator/content and adult-content folders are excluded from canonical provider counts and retained for separate review.
