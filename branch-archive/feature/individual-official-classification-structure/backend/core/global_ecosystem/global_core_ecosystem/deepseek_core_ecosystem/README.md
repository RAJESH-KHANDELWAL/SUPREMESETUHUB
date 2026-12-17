# DEEPSEEK CORE ECOSYSTEM

Official snapshot: 2026-12-01. Existing provider root and existing capability architecture are preserved.

## Official products
- DeepSeek Web — `deepseek_web_core_ecosystem/` — https://chat.deepseek.com
- DeepSeek Harness — `deepseek_harness_core_ecosystem/` — official desktop agent harness
- DeepSeek API Platform — `deepseek_api_platform_core_ecosystem/` — https://platform.deepseek.com

Research/release model families: V4.1, V4, V3.2, V3.1, R1 and V3. These are separate from current API aliases.

## API model aliases
- `deepseek-flash` → DeepSeek-V4.1-Flash-1017 (text + image)
- `deepseek-v4-pro` → DeepSeek-V4-Pro-0813 (text)
- Retired legacy aliases: `deepseek-v4-flash`, `deepseek-v4-flash-vision-exp`.
- Authenticated `GET /models` is authoritative for live account availability.

Existing Chat Completions, Responses, Search and Fetch capabilities remain. New Core capabilities cover Anthropic Messages, FIM Beta, Files, Models, Balance, OCR, TTS and ASR. Core owns metadata/contracts/policy only; API owns HTTP transport; Engine owns execution. No live calls or credential checks are made by Core.
