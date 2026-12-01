<?php
declare(strict_types=1);
/** Official Cohere product/model/API inventory snapshot, source date 2026-12-01. */
return json_decode(<<<'JSON'
{
  "source_date": "2026-12-01",
  "sources": {
    "products": "https://cohere.com/products",
    "models": "https://docs.cohere.com/docs/models",
    "api": "https://docs.cohere.com/reference/about",
    "platforms": "https://docs.cohere.com/docs/get-started-installation"
  },
  "products": [
    "North",
    "Compass",
    "Command",
    "Embed",
    "Rerank",
    "Parse",
    "Cohere Transcribe"
  ],
  "model_families": {
    "command": [
      "command-a-plus-05-2026",
      "command-a-03-2025",
      "command-r7b-12-2024",
      "command-a-translate-08-2025",
      "command-a-reasoning-08-2025",
      "command-a-vision-07-2025",
      "command-r-08-2024",
      "command-r-plus-08-2024"
    ],
    "north": [
      "north-small-translate-1.0",
      "north-mini-code-1.0"
    ],
    "embed": [
      "embed-v5.0-pro",
      "embed-v5.0-fast",
      "embed-v4.0",
      "embed-english-v3.0",
      "embed-english-light-v3.0",
      "embed-multilingual-v3.0",
      "embed-multilingual-light-v3.0"
    ],
    "rerank": [
      "rerank-v5.0-pro",
      "rerank-v5.0-fast",
      "rerank-v4.0-pro",
      "rerank-v4.0-fast",
      "rerank-v3.5",
      "rerank-english-v3.0",
      "rerank-multilingual-v3.0"
    ],
    "parse": [
      "parse-v5.0"
    ],
    "transcribe": [
      "cohere-transcribe-03-2026",
      "cohere-transcribe-arabic-07-2026"
    ],
    "aya": [
      "tiny-aya-global",
      "tiny-aya-earth",
      "tiny-aya-fire",
      "tiny-aya-water",
      "c4ai-aya-expanse-32b",
      "c4ai-aya-vision-32b"
    ]
  },
  "api_endpoints": [
    {
      "name": "Chat",
      "method": "POST",
      "path": "/v2/chat",
      "url": "https://docs.cohere.com/v2/reference/chat",
      "folder": "cohere_command_api_ecosystem"
    },
    {
      "name": "Embed",
      "method": "POST",
      "path": "/v2/embed",
      "url": "https://docs.cohere.com/reference/embed",
      "folder": "cohere_embed_api_ecosystem"
    },
    {
      "name": "Rerank",
      "method": "POST",
      "path": "/v2/rerank",
      "url": "https://docs.cohere.com/reference/rerank",
      "folder": "cohere_rerank_api_ecosystem"
    },
    {
      "name": "Parse",
      "method": "POST",
      "path": "/v2/parse",
      "url": "https://docs.cohere.com/v2/reference/parse",
      "folder": "cohere_parse_api_ecosystem"
    },
    {
      "name": "Audio Transcriptions",
      "method": "POST",
      "path": "/v2/audio/transcriptions",
      "url": "https://docs.cohere.com/reference/create-audio-transcription",
      "folder": "cohere_audio_transcriptions_api_ecosystem"
    },
    {
      "name": "Models",
      "method": "GET",
      "path": "/v1/models",
      "url": "https://docs.cohere.com/reference/list-models",
      "folder": "cohere_models_api_ecosystem"
    }
  ],
  "product_api_mapping": {
    "North": [
      "Chat"
    ],
    "Compass": [
      "Embed",
      "Rerank",
      "Parse"
    ],
    "Command": [
      "Chat"
    ],
    "Embed": [
      "Embed"
    ],
    "Rerank": [
      "Rerank"
    ],
    "Parse": [
      "Parse"
    ],
    "Cohere Transcribe": [
      "Audio Transcriptions"
    ],
    "Aya": [
      "Chat"
    ]
  },
  "legacy_api_families": [
    {
      "name": "Classify",
      "method": "POST",
      "path": "/v1/classify",
      "status": "deprecated"
    },
    {
      "name": "Tokenize",
      "method": "POST",
      "path": "/v1/tokenize",
      "status": "legacy-v1"
    }
  ],
  "access_platforms": [
    "Cohere Platform",
    "Model Vault",
    "Private Deployments",
    "Amazon Bedrock",
    "Amazon SageMaker",
    "Microsoft Azure AI Foundry",
    "Oracle OCI Generative AI Service",
    "OpenRouter"
  ],
  "sdk_languages": [
    "Python",
    "TypeScript",
    "Java",
    "Go"
  ],
  "coverage_note": "Dated official inventory snapshot. North and Compass are product surfaces, not separate public endpoints; Compass maps to Embed + Rerank + Parse. Legacy/deprecated endpoints are not counted as current v2 APIs. Availability varies by account and platform."
}
JSON, true, 512, JSON_THROW_ON_ERROR);
