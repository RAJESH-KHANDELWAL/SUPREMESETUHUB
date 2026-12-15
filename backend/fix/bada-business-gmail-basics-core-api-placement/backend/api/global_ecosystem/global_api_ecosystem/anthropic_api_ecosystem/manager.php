<?php
declare(strict_types=1);

/** Anthropic API catalog facade; no credentials or live provider calls. */
require_once __DIR__ . '/AnthropicAPICatalog.php';

final class AnthropicAPIEcosystemManager
{
    public const NAME = 'ANTHROPIC API ECOSYSTEM';
    public const PROVIDER = 'Anthropic';
    public const ROOT_PATH = 'backend/api/global_ecosystem/global_api_ecosystem/anthropic_api_ecosystem';

    public static function status(): array
    {
        $items = AnthropicAPICatalog::list();
        return [
            'success' => true,
            'provider' => self::PROVIDER,
            'name' => self::NAME,
            'api_family_count' => count($items),
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }

    public static function listApis(): array
    {
        return ['success' => true, 'apis' => AnthropicAPICatalog::list()];
    }

    public static function getApi(string $apiId): ?array
    {
        return AnthropicAPICatalog::get($apiId);
    }
}
