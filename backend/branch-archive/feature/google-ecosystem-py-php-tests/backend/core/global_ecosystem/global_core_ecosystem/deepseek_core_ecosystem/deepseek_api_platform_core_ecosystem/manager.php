<?php
declare(strict_types=1);
final class DeepSeekApiPlatformCoreManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "product": "DeepSeek API Platform",
  "kind": "developer_api_platform",
  "description": "Developer platform for API access, keys and usage management.",
  "url": "https://platform.deepseek.com",
  "source": "https://www.deepseek.com/en/",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
