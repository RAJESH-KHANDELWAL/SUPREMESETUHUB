# Cerebras Inference API Ecosystem

Canonical metadata package for Cerebras Inference.

- Provider ID: `cerebras`
- Provider type: `inference_platform`
- Official documentation: https://docs.cerebras.ai/
- Scope: Cerebras developer platform for hosted inference and AI model workloads.
- Integration status: `NOT_CONFIGURED`
- API transport implemented in this package: `false`
- Live connection verified: `false`

The package exposes provider identity and readiness metadata only. Implement authentication, SDK clients, endpoints, retries, rate limits and response normalization only after reviewing the current first-party API reference and adding provider-specific tests. Never commit API keys or tokens. Do not mark a connection live until deployment credentials and a provider smoke test succeed.
