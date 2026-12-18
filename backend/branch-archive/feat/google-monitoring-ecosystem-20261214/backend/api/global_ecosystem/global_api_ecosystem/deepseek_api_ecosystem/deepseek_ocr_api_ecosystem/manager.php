<?php
declare(strict_types=1);
final class DeepSeekOcrApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "ocr",
  "name": "OCR",
  "operations": [
    {
      "method": "POST",
      "path": "/v1/tools/ocr"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/ocr/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
