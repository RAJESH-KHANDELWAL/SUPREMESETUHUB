<?php
declare(strict_types=1);
/** Compass official product metadata; no live provider calls. */
final class CohereCompassCoreManager {
 public static function getCatalog(): array {
  return json_decode(<<<'JSON'
{
  "provider": "cohere",
  "product": "Compass",
  "kind": "enterprise_search_bundle",
  "description": "Search bundle composed of Embed, Rerank and Parse; not a standalone HTTP endpoint.",
  "models": [],
  "api_families": [
    "EMBED",
    "RERANK",
    "PARSE"
  ],
  "source": "https://cohere.com/products",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR);
 }
}
