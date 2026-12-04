<?php
declare(strict_types=1);

/** Read-only metadata contract for the Google DATABASE layer. */
final class GoogleDatabaseManager
{
    public const PROVIDER_ID = 'google';
    public const LAYER = 'DATABASE';
    public const ROOT_PATH = 'backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem';

    public static function status(): array
    {
        return [
            'provider_id' => self::PROVIDER_ID,
            'layer' => self::LAYER,
            'ecosystem' => 'GOOGLE DATABASE ECOSYSTEM',
            'root_path' => self::ROOT_PATH,
            'connection_status' => 'not_configured',
            'database_connection_verified' => false,
            'query_execution_enabled' => false,
            'migrations_enabled' => false,
        ];
    }
}
