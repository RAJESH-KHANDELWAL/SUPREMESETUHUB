<?php
declare(strict_types=1);
return json_decode(<<<'JSON'
{
  "source_date": "2026-12-01",
  "sources": {
    "official_site": "https://www.deepseek.com/en/",
    "api_docs": "https://api-docs.deepseek.com/",
    "models": "https://api-docs.deepseek.com/api/list-models/",
    "pricing": "https://api-docs.deepseek.com/quick_start/pricing/"
  },
  "products": [
    {
      "name": "DeepSeek Web",
      "slug": "web",
      "kind": "consumer_ai_application",
      "url": "https://chat.deepseek.com"
    },
    {
      "name": "DeepSeek Harness",
      "slug": "harness",
      "kind": "desktop_agent_harness",
      "url": "https://www.deepseek.com/en/"
    },
    {
      "name": "DeepSeek API Platform",
      "slug": "api_platform",
      "kind": "developer_api_platform",
      "url": "https://platform.deepseek.com"
    }
  ],
  "product_count": 3,
  "model_catalogue": {
    "api_model_aliases": [
      {
        "id": "deepseek-flash",
        "status": "current",
        "mapped_model": "DeepSeek-V4.1-Flash-1017",
        "modalities": [
          "text",
          "image"
        ]
      },
      {
        "id": "deepseek-v4-pro",
        "status": "current",
        "mapped_model": "DeepSeek-V4-Pro-0813",
        "modalities": [
          "text"
        ]
      }
    ],
    "retired_legacy_aliases": [
      {
        "id": "deepseek-v4-flash",
        "status": "retired_legacy_alias",
        "served_by": "DeepSeek-V4.1-Flash-1017"
      },
      {
        "id": "deepseek-v4-flash-vision-exp",
        "status": "retired_legacy_alias",
        "served_by": "DeepSeek-V4.1-Flash-1017"
      }
    ],
    "research_and_release_families": [
      "DeepSeek V4.1",
      "DeepSeek V4",
      "DeepSeek V3.2",
      "DeepSeek V3.1",
      "DeepSeek R1",
      "DeepSeek V3"
    ],
    "discovery_endpoint": "GET /models"
  },
  "api_base_urls": {
    "openai_compatible": "https://api.deepseek.com",
    "anthropic_compatible": "https://api.deepseek.com/anthropic",
    "fim_beta": "https://api.deepseek.com/beta"
  },
  "api_families": [
    {
      "name": "Chat Completions",
      "family": "chat_completions",
      "official_reference": "https://api-docs.deepseek.com/api/create-chat-completion/"
    },
    {
      "name": "Responses",
      "family": "responses",
      "official_reference": "https://api-docs.deepseek.com/api/create-response/"
    },
    {
      "name": "Anthropic Messages",
      "family": "anthropic_messages",
      "official_reference": "https://api-docs.deepseek.com/api/create-message/"
    },
    {
      "name": "FIM Completion (Beta)",
      "family": "fim_completion",
      "official_reference": "https://api-docs.deepseek.com/api/create-completion/"
    },
    {
      "name": "Models",
      "family": "models",
      "official_reference": "https://api-docs.deepseek.com/api/list-models/"
    },
    {
      "name": "User Balance",
      "family": "user_balance",
      "official_reference": "https://api-docs.deepseek.com/api/get-user-balance/"
    },
    {
      "name": "Files",
      "family": "files",
      "official_reference": "https://api-docs.deepseek.com/guides/files_api/"
    },
    {
      "name": "Search",
      "family": "search",
      "official_reference": "https://api-docs.deepseek.com/api/search/"
    },
    {
      "name": "Fetch",
      "family": "fetch",
      "official_reference": "https://api-docs.deepseek.com/api/fetch/"
    },
    {
      "name": "OCR",
      "family": "ocr",
      "official_reference": "https://api-docs.deepseek.com/api/ocr/"
    },
    {
      "name": "Text to Speech",
      "family": "text_to_speech",
      "official_reference": "https://api-docs.deepseek.com/api/tts/"
    },
    {
      "name": "Speech to Text",
      "family": "speech_to_text",
      "official_reference": "https://api-docs.deepseek.com/api/asr/"
    }
  ],
  "api_family_count": 12,
  "api_operations": [
    {
      "name": "Chat Completions",
      "method": "POST",
      "path": "/chat/completions",
      "family": "chat_completions"
    },
    {
      "name": "Responses",
      "method": "POST",
      "path": "/responses",
      "family": "responses"
    },
    {
      "name": "Anthropic Messages",
      "method": "POST",
      "path": "/anthropic/v1/messages",
      "family": "anthropic_messages"
    },
    {
      "name": "FIM Completion (Beta)",
      "method": "POST",
      "path": "/completions",
      "family": "fim_completion"
    },
    {
      "name": "List Models",
      "method": "GET",
      "path": "/models",
      "family": "models"
    },
    {
      "name": "Get User Balance",
      "method": "GET",
      "path": "/user/balance",
      "family": "user_balance"
    },
    {
      "name": "Upload File",
      "method": "POST",
      "path": "/files",
      "family": "files"
    },
    {
      "name": "List Files",
      "method": "GET",
      "path": "/files",
      "family": "files"
    },
    {
      "name": "Retrieve File",
      "method": "GET",
      "path": "/files/{file_id}",
      "family": "files"
    },
    {
      "name": "Delete File",
      "method": "DELETE",
      "path": "/files/{file_id}",
      "family": "files"
    },
    {
      "name": "Search",
      "method": "POST",
      "path": "/v1/tools/search",
      "family": "search"
    },
    {
      "name": "Fetch",
      "method": "POST",
      "path": "/v1/tools/fetch",
      "family": "fetch"
    },
    {
      "name": "OCR",
      "method": "POST",
      "path": "/v1/tools/ocr",
      "family": "ocr"
    },
    {
      "name": "Text to Speech",
      "method": "POST",
      "path": "/v1/tools/tts",
      "family": "text_to_speech"
    },
    {
      "name": "Speech to Text",
      "method": "POST",
      "path": "/v1/tools/asr",
      "family": "speech_to_text"
    }
  ],
  "api_operation_count": 15
}
JSON, true, 512, JSON_THROW_ON_ERROR);
