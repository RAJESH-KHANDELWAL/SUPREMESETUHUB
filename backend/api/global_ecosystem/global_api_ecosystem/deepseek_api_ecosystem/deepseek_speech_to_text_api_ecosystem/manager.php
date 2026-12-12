<?php
declare(strict_types=1);
final class DeepSeekSpeechToTextApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "speech_to_text",
  "name": "Speech to Text",
  "operations": [
    {
      "method": "POST",
      "path": "/v1/tools/asr"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/asr/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
