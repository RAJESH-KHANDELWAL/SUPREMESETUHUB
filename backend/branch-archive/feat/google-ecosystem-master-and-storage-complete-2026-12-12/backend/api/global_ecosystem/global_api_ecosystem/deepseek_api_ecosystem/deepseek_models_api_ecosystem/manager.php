<?php
declare(strict_types=1);
final class DeepSeekModelsApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "models",
  "name": "List Models",
  "operations": [
    {
      "method": "GET",
      "path": "/models"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/list-models/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
