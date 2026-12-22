<?php
declare(strict_types=1);
final class DeepSeekResearchModelsCoreManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "product": "DeepSeek Research Models",
  "kind": "research_model_families",
  "description": "Research/release families V4.1, V4, V3.2, V3.1, R1 and V3; distinct from API model aliases.",
  "url": "https://www.deepseek.com/en/",
  "source": "https://www.deepseek.com/en/",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
