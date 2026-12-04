<?php
declare(strict_types=1);
final class DeepSeekFimCompletionApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "fim_completion",
  "name": "FIM Completion (Beta)",
  "operations": [
    {
      "method": "POST",
      "path": "/completions"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/create-completion/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
