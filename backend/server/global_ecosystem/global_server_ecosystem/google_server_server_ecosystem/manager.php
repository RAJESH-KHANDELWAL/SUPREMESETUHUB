<?php
declare(strict_types=1);

/** Read-only metadata facade for the Google SERVER provider namespace. */
final class GoogleServerManager
{
    public const PROVIDER_ID = 'google';
    public const LAYER = 'SERVER';
    public const ROOT_PATH = 'backend/server/global_ecosystem/global_server_ecosystem/google_server_server_ecosystem';

    public static function status(): array
    {
        return [
            'provider_id' => self::PROVIDER_ID,
            'layer' => self::LAYER,
            'ecosystem' => 'GOOGLE SERVER ECOSYSTEM',
            'root_path' => self::ROOT_PATH,
            'provisioning_enabled' => false,
            'live_server_connection_verified' => false,
        ];
    }
}
