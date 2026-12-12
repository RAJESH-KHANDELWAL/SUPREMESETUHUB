<?php
declare(strict_types=1);
final class DeepSeekAnthropicMessagesApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "anthropic_messages",
  "name": "Anthropic Messages",
  "operations": [
    {
      "method": "POST",
      "path": "/anthropic/v1/messages"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/create-message/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
