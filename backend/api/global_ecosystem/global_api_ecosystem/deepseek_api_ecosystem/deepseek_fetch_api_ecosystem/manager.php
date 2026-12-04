<?php
declare(strict_types=1);
final class DeepSeekFetchApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "fetch",
  "name": "Fetch",
  "operations": [
    {
      "method": "POST",
      "path": "/v1/tools/fetch"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/fetch/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
