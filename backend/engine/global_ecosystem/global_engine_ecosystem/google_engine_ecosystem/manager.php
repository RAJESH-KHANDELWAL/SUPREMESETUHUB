<?php
declare(strict_types=1);

/** Read-only metadata facade for the Google ENGINE layer. */
final class GoogleEngineManager
{
    public const PROVIDER_ID = 'google';
    public const LAYER = 'ENGINE';
    public const ROOT_PATH = 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem';

    public static function status(): array
    {
        return [
            'provider_id' => self::PROVIDER_ID,
            'layer' => self::LAYER,
            'ecosystem' => 'GOOGLE ENGINE ECOSYSTEM',
            'root_path' => self::ROOT_PATH,
            'execution_handler_configured' => false,
            'execution_enabled' => false,
            'remote_requests_performed' => 0,
        ];
    }
}
