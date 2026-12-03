<?php
declare(strict_types=1);
final class DeepSeekTextToSpeechApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "text_to_speech",
  "name": "Text to Speech",
  "operations": [
    {
      "method": "POST",
      "path": "/v1/tools/tts"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/tts/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
