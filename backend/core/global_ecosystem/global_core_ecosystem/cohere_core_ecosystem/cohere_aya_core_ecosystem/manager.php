<?php
declare(strict_types=1);
/** Aya official product metadata; no live provider calls. */
final class CohereAyaCoreManager {
 public static function getCatalog(): array {
  return json_decode(<<<'JSON'
{
  "provider": "cohere",
  "product": "Aya",
  "kind": "multilingual_model_family",
  "description": "Additional Cohere model family, separate from the seven top-level products.",
  "models": [
    "tiny-aya-global",
    "tiny-aya-earth",
    "tiny-aya-fire",
    "tiny-aya-water",
    "c4ai-aya-expanse-32b",
    "c4ai-aya-vision-32b"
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
