<?php
declare(strict_types=1);
final class DeepSeekSearchApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "search",
  "name": "Search",
  "operations": [
    {
      "method": "POST",
      "path": "/v1/tools/search"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/search/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
