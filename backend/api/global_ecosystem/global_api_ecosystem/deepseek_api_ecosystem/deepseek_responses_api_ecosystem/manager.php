<?php
declare(strict_types=1);
final class DeepSeekResponsesApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "responses",
  "name": "Responses",
  "operations": [
    {
      "method": "POST",
      "path": "/responses"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/create-response/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
