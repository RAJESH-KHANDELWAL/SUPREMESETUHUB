<?php
declare(strict_types=1);
final class DeepSeekChatCompletionsApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "chat_completions",
  "name": "Chat Completions",
  "operations": [
    {
      "method": "POST",
      "path": "/chat/completions"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/create-chat-completion/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
