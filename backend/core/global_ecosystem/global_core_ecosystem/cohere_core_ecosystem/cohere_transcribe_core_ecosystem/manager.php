<?php
declare(strict_types=1);
/** Cohere Transcribe official product metadata; no live provider calls. */
final class CohereTranscribeCoreManager {
 public static function getCatalog(): array {
  return json_decode(<<<'JSON'
{
  "provider": "cohere",
  "product": "Cohere Transcribe",
  "kind": "speech_to_text",
  "description": "Speech-to-text model family.",
  "models": [
    "cohere-transcribe-03-2026",
    "cohere-transcribe-arabic-07-2026"
  ],
  "api_families": [
    "AUDIO_TRANSCRIPTIONS"
  ],
  "source": "https://cohere.com/products",
  "source_date": "2026-12-01",
  "live_provider_calls_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR);
 }
}
