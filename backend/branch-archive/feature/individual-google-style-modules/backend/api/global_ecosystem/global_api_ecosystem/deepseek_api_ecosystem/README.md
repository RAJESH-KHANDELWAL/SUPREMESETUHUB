# DEEPSEEK API ECOSYSTEM

Official API family inventory snapshot: 2026-12-01. Existing provider root and original API families are retained.

## Official API families
| Folder | Operations | Purpose |
|---|---|---|
| `deepseek_chat_completions_api_ecosystem/` | `POST /chat/completions` | Chat Completions |
| `deepseek_responses_api_ecosystem/` | `POST /responses` | Responses |
| `deepseek_anthropic_messages_api_ecosystem/` | `POST /anthropic/v1/messages` | Anthropic Messages |
| `deepseek_fim_completion_api_ecosystem/` | `POST /completions` | FIM Completion (Beta) |
| `deepseek_models_api_ecosystem/` | `GET /models` | List Models |
| `deepseek_user_balance_api_ecosystem/` | `GET /user/balance` | Get User Balance |
| `deepseek_files_api_ecosystem/` | `POST /files`, `GET /files`, `GET /files/{file_id}`, `DELETE /files/{file_id}` | Files API |
| `deepseek_search_api_ecosystem/` | `POST /v1/tools/search` | Search |
| `deepseek_fetch_api_ecosystem/` | `POST /v1/tools/fetch` | Fetch |
| `deepseek_ocr_api_ecosystem/` | `POST /v1/tools/ocr` | OCR |
| `deepseek_text_to_speech_api_ecosystem/` | `POST /v1/tools/tts` | Text to Speech |
| `deepseek_speech_to_text_api_ecosystem/` | `POST /v1/tools/asr` | Speech to Text |

Base URLs: OpenAI-compatible `https://api.deepseek.com`; Anthropic-compatible `https://api.deepseek.com/anthropic`; FIM beta `https://api.deepseek.com/beta`.

Current aliases: `deepseek-flash` (V4.1-Flash-1017) and `deepseek-v4-pro` (V4-Pro-0813). Use `GET /models` for live account availability. FIM is beta. File deletion and balance access require application authorization/audit. Managers are metadata-only and do not send requests or validate credentials.
