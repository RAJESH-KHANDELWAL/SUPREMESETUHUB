<?php
declare(strict_types=1);
/** Parse official product metadata; no live provider calls. */
final class CohereParseCoreManager {
 public static function getCatalog(): array {
  return json_decode(<<<'JSON'
{
  "provider": "cohere",
  "product": "Parse",
  "kind": "document_vision_parser",
  "description": "Document parsing and vision.",
  "models": [
    "parse-v5.0"
  ],
  "api_families": [
    "PARSE"
  ],
  "source": "https://cohere.com/products",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR);
 }
}
