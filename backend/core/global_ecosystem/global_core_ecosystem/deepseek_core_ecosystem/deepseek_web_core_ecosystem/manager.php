<?php
declare(strict_types=1);
final class DeepSeekWebCoreManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "product": "DeepSeek Web",
  "kind": "consumer_ai_application",
  "description": "Official DeepSeek web application surface; no API endpoint is inferred.",
  "url": "https://chat.deepseek.com",
  "source": "https://www.deepseek.com/en/",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
