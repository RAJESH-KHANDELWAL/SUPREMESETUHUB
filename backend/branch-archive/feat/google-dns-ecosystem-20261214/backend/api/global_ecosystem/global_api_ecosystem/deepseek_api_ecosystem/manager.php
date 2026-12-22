<?php
declare(strict_types=1);
final class DeepSeekApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider_id": "deepseek",
  "name": "DEEPSEEK API ECOSYSTEM",
  "status": "DOCUMENTED_CATALOG_ONLY",
  "live_connection_verified": false,
  "api_base_urls": {
    "openai_compatible": "https://api.deepseek.com",
    "anthropic_compatible": "https://api.deepseek.com/anthropic",
    "fim_beta": "https://api.deepseek.com/beta"
  },
  "api_families": [
    {
      "id": "chat_completions",
      "name": "DEEPSEEK CHAT COMPLETIONS API ECOSYSTEM",
      "folder": "deepseek_chat_completions_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/chat/completions"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/create-chat-completion/"
    },
    {
      "id": "responses",
      "name": "DEEPSEEK RESPONSES API ECOSYSTEM",
      "folder": "deepseek_responses_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/responses"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/create-response/"
    },
    {
      "id": "anthropic_messages",
      "name": "DEEPSEEK ANTHROPIC MESSAGES API ECOSYSTEM",
      "folder": "deepseek_anthropic_messages_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/anthropic/v1/messages"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/create-message/"
    },
    {
      "id": "fim_completion",
      "name": "DEEPSEEK FIM COMPLETION (BETA) API ECOSYSTEM",
      "folder": "deepseek_fim_completion_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/completions"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/create-completion/"
    },
    {
      "id": "models",
      "name": "DEEPSEEK LIST MODELS API ECOSYSTEM",
      "folder": "deepseek_models_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "GET",
          "path": "/models"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/list-models/"
    },
    {
      "id": "user_balance",
      "name": "DEEPSEEK GET USER BALANCE API ECOSYSTEM",
      "folder": "deepseek_user_balance_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "GET",
          "path": "/user/balance"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/get-user-balance/"
    },
    {
      "id": "files",
      "name": "DEEPSEEK FILES API API ECOSYSTEM",
      "folder": "deepseek_files_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/files"
        },
        {
          "method": "GET",
          "path": "/files"
        },
        {
          "method": "GET",
          "path": "/files/{file_id}"
        },
        {
          "method": "DELETE",
          "path": "/files/{file_id}"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/guides/files_api/"
    },
    {
      "id": "search",
      "name": "DEEPSEEK SEARCH API ECOSYSTEM",
      "folder": "deepseek_search_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/v1/tools/search"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/search/"
    },
    {
      "id": "fetch",
      "name": "DEEPSEEK FETCH API ECOSYSTEM",
      "folder": "deepseek_fetch_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/v1/tools/fetch"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/fetch/"
    },
    {
      "id": "ocr",
      "name": "DEEPSEEK OCR API ECOSYSTEM",
      "folder": "deepseek_ocr_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/v1/tools/ocr"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/ocr/"
    },
    {
      "id": "text_to_speech",
      "name": "DEEPSEEK TEXT TO SPEECH API ECOSYSTEM",
      "folder": "deepseek_text_to_speech_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/v1/tools/tts"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/tts/"
    },
    {
      "id": "speech_to_text",
      "name": "DEEPSEEK SPEECH TO TEXT API ECOSYSTEM",
      "folder": "deepseek_speech_to_text_api_ecosystem",
      "status": "documented_metadata",
      "operations": [
        {
          "method": "POST",
          "path": "/v1/tools/asr"
        }
      ],
      "official_reference": "https://api-docs.deepseek.com/api/asr/"
    }
  ],
  "source_date": "2026-12-01",
  "credential_source": "server_side_secret_store"
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
