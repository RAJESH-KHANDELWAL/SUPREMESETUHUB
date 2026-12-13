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

    private static function validateCatalog(): array
    {
        $raw = file_get_contents(__DIR__ . '/category_index.json');
        $index = json_decode($raw === false ? '' : $raw, true);
        $folders = is_array($index) ? ($index['folders'] ?? null) : null;
        if (!is_array($folders)) {
            return [
                'valid' => false,
                'indexed_folder_count' => 0,
                'missing_category_directories' => [],
            ];
        }

        $missing = [];
        foreach ($folders as $row) {
            $folder = is_array($row) ? ($row['folder'] ?? null) : null;
            if (!is_string($folder)
                || !preg_match('/^google_[a-z0-9_]+_storage_ecosystem$/', $folder)
                || !is_dir(__DIR__ . DIRECTORY_SEPARATOR . $folder)) {
                $missing[] = is_string($folder) ? $folder : '[invalid-folder-entry]';
            }
        }

        return [
            'valid' => count($folders) === ($index['category_folder_count'] ?? null) && $missing === [],
            'indexed_folder_count' => count($folders),
            'missing_category_directories' => $missing,
        ];
    }

    public static function status(): array
    {
        return [
            'provider' => 'Google',
            'layer' => 'STORAGE',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'adapter' => 'application-owned storage adapters',
            'google_cloud_connection_verified' => false,
            'catalog_validation' => self::validateCatalog(),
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
