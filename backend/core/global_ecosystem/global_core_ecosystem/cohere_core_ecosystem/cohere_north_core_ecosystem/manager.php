<?php
declare(strict_types=1);
/** North official product metadata; no live provider calls. */
final class CohereNorthCoreManager {
 public static function getCatalog(): array {
  return json_decode(<<<'JSON'
{
  "provider": "cohere",
  "product": "North",
  "kind": "enterprise_ai_workspace",
  "description": "Enterprise AI workspace; no separate public North endpoint asserted.",
  "models": [
    "north-small-translate-1.0",
    "north-mini-code-1.0"
  ],
  "api_families": [
    "CHAT"
  ],
  "source": "https://cohere.com/products",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR);
 }
}
