<?php
declare(strict_types=1);

/**
 * PHP contract facade for the project-owned Google Storage ecosystem layer.
 * It does not represent a live Google Cloud Storage connection.
 */
final class GoogleStorageEcosystemManager
{
    public const NAME = 'GOOGLE STORAGE ECOSYSTEM';
    public const ROOT_PATH = 'backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem';

    public static function status(): array
    {
        return [
            'provider' => 'Google',
            'layer' => 'STORAGE',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'adapter' => 'LocalJSONStore',
            'provider_cloud_connection_verified' => false,
            'official_catalog_snapshots' => 'AVAILABLE_LOCAL_METADATA_STORAGE',
        ];
    }

    public static function validateRecordKey(string $key): string
    {
        if (!preg_match('/^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/', $key)) {
            throw new InvalidArgumentException('INVALID_STORAGE_RECORD_KEY');
        }
        return $key;
    }
}
