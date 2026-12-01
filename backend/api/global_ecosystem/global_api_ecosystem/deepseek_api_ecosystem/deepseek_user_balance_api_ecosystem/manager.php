<?php
declare(strict_types=1);
final class DeepSeekUserBalanceApiManager { public static function getCatalog(): array { return json_decode(<<<'JSON'
{
  "provider": "deepseek",
  "family": "user_balance",
  "name": "Get User Balance",
  "operations": [
    {
      "method": "GET",
      "path": "/user/balance"
    }
  ],
  "official_reference": "https://api-docs.deepseek.com/api/get-user-balance/",
  "source_date": "2026-12-01",
  "live_call_enabled": false
}
JSON, true, 512, JSON_THROW_ON_ERROR); } }
