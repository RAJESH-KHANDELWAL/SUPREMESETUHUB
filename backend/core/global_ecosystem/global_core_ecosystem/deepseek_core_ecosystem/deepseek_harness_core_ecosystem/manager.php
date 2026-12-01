<?php
declare(strict_types=1);
final class DeepSeekHarnessCoreManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "product": "DeepSeek Harness",
  "kind": "desktop_agent_harness",
  "description": "Official desktop agent harness product; API capabilities remain separately catalogued.",
  "url": "https://www.deepseek.com/en/",
  "source": "https://www.deepseek.com/en/",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
