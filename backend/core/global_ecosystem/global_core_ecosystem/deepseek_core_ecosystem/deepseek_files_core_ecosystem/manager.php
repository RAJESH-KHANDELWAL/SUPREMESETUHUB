<?php
declare(strict_types=1);
final class DeepSeekFilesCoreManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "capability": "Files API",
  "endpoint": "POST /files; GET /files; GET /files/{file_id}; DELETE /files/{file_id}",
  "status": "CONTRACT_ONLY",
  "source": "https://api-docs.deepseek.com/",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
