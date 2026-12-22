<?php
declare(strict_types=1);
final class DeepSeekFilesApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "files",
  "name": "Files API",
  "operations": [
    {
      "method": "POST",
      "path": "/files"
    },
    {
      "method": "GET",
      "path": "/files"
    },
    {
      "method": "GET",
      "path": "/files/{file_id}"
    },
    {
      "method": "DELETE",
      "path": "/files/{file_id}"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/guides/files_api/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
