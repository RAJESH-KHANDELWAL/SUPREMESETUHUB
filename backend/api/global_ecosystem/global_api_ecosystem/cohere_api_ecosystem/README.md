# COHERE API ECOSYSTEM

Existing provider root preserved. This tree represents documented HTTP endpoints, not every product/model family.

## Documented endpoint inventory
| Folder | Method | Path |
|---|---|---|
| `cohere_command_api_ecosystem/` | POST | `/v2/chat` |
| `cohere_embed_api_ecosystem/` | POST | `/v2/embed` |
| `cohere_rerank_api_ecosystem/` | POST | `/v2/rerank` |
| `cohere_parse_api_ecosystem/` | POST | `/v2/parse` |
| `cohere_audio_transcriptions_api_ecosystem/` | POST | `/v2/audio/transcriptions` |
| `cohere_models_api_ecosystem/` | GET | `/v1/models` |

Classify remains as a deprecated v1 compatibility folder; Tokenize remains as a legacy v1 folder. Neither is counted among the six documented inventory endpoints. North and Compass are product surfaces, not standalone HTTP endpoints; Compass maps to Embed + Rerank + Parse.

Official references: https://docs.cohere.com/v2/reference/chat, https://docs.cohere.com/reference/embed, https://docs.cohere.com/reference/rerank, https://docs.cohere.com/v2/reference/parse, https://docs.cohere.com/reference/create-audio-transcription, https://docs.cohere.com/reference/list-models

All managers are metadata-only. No live requests or credential checks are performed.
