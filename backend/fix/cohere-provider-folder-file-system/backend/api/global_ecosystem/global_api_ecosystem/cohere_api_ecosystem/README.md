# COHERE API ECOSYSTEM

Root managers: `manager.py` and `manager.php`. The existing `cohere_api_ecosystem.py` remains the provider registry.

## Documented v2 API family folders
| Folder | Official endpoint |
|---|---|
| `cohere_command_api_ecosystem/` | `POST /v2/chat` |
| `cohere_embed_api_ecosystem/` | `POST /v2/embed` |
| `cohere_rerank_api_ecosystem/` | `POST /v2/rerank` |
| `cohere_parse_api_ecosystem/` | `POST /v2/parse` |
| `cohere_audio_transcriptions_api_ecosystem/` | `POST /v2/audio/transcriptions` |

Every API family folder contains `manager.py` and `manager.php`. Parse and Audio Transcriptions now also have dedicated endpoint metadata modules and README files. Existing Classify and Tokenize folders remain for legacy compatibility and receive matching manager facades; they are not counted as current documented v2 endpoints.

Official references:
- https://docs.cohere.com/v2/reference/chat
- https://docs.cohere.com/reference/embed
- https://docs.cohere.com/reference/rerank
- https://docs.cohere.com/v2/reference/parse
- https://docs.cohere.com/reference/create-audio-transcription

All managers are metadata-only. They do not make network calls, validate API credentials, or claim live connectivity.
