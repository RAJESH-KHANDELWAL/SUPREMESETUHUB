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
        $indexRaw = file_get_contents(__DIR__ . '/category_index.json');
        $supplementalRaw = file_get_contents(__DIR__ . '/supplemental_storage_namespaces.json');
        $manifestRaw = file_get_contents(__DIR__ . '/ecosystem_manifest.json');
        $index = json_decode($indexRaw === false ? '' : $indexRaw, true);
        $supplemental = json_decode($supplementalRaw === false ? '' : $supplementalRaw, true);
        $manifest = json_decode($manifestRaw === false ? '' : $manifestRaw, true);

        $folders = is_array($index) ? ($index['folders'] ?? null) : null;
        $supplementalRows = is_array($supplemental) ? ($supplemental['folders'] ?? null) : null;
        $requiredScaffold = is_array($supplemental) ? ($supplemental['required_scaffold_files'] ?? null) : null;
        if (!is_array($folders) || !is_array($supplementalRows) || !is_array($requiredScaffold) || !is_array($manifest)) {
            return [
                'valid' => false,
                'indexed_folder_count' => 0,
                'supplemental_folder_count' => 0,
                'actual_folder_count' => 0,
                'missing_category_directories' => [],
                'missing_supplemental_folders' => [],
                'missing_supplemental_scaffolds' => [],
            ];
        }

        $canonicalNames = [];
        $missingCanonical = [];
        foreach ($folders as $row) {
            $folder = is_array($row) ? ($row['folder'] ?? null) : null;
            if (!is_string($folder) || !preg_match('/^google_[a-z0-9_]+_storage_ecosystem$/', $folder)) {
                $missingCanonical[] = '[invalid-folder-entry]';
                continue;
            }
            $canonicalNames[] = $folder;
            if (!is_dir(__DIR__ . DIRECTORY_SEPARATOR . $folder) || is_link(__DIR__ . DIRECTORY_SEPARATOR . $folder)) {
                $missingCanonical[] = $folder;
            }
        }

        $supplementalNames = [];
        $missingSupplemental = [];
        $missingScaffolds = [];
        $classificationValid = true;
        $pathsMatch = true;
        foreach ($supplementalRows as $row) {
            if (!is_array($row)) {
                $missingSupplemental[] = '[invalid-folder-entry]';
                $classificationValid = false;
                $pathsMatch = false;
                continue;
            }
            $folder = $row['folder'] ?? null;
            if (!is_string($folder) || !preg_match('/^google_[a-z0-9_]+_storage_ecosystem$/', $folder)) {
                $missingSupplemental[] = is_string($folder) ? $folder : '[invalid-folder-entry]';
                $classificationValid = false;
                $pathsMatch = false;
                continue;
            }
            $supplementalNames[] = $folder;
            $directory = __DIR__ . DIRECTORY_SEPARATOR . $folder;
            if (!is_dir($directory) || is_link($directory)) {
                $missingSupplemental[] = $folder;
            }
            foreach ($requiredScaffold as $filename) {
                if (!is_string($filename) || $filename === '' || $filename === '.' || $filename === '..'
                    || str_contains($filename, '/') || str_contains($filename, '\\')
                    || !is_file($directory . DIRECTORY_SEPARATOR . $filename)) {
                    $missingScaffolds[] = $folder . '/' . (is_string($filename) ? $filename : '[invalid-scaffold]');
                }
            }
            if (($row['classification'] ?? null) !== 'SUPPLEMENTAL_REPOSITORY_NAMESPACE'
                || ($row['canonical_category'] ?? null) !== false
                || ($row['official_product_verified'] ?? null) !== false
                || ($row['technical_mapping_status'] ?? null) !== 'REPOSITORY_CONTRACT_ONLY') {
                $classificationValid = false;
            }
            if (($row['path'] ?? null) !== self::ROOT_PATH . '/' . $folder . '/') {
                $pathsMatch = false;
            }
        }

        $actualNames = [];
        foreach (scandir(__DIR__) ?: [] as $entry) {
            if ($entry === '.' || $entry === '..') continue;
            $path = __DIR__ . DIRECTORY_SEPARATOR . $entry;
            if (is_dir($path) && !is_link($path)
                && str_starts_with($entry, 'google_')
                && str_ends_with($entry, '_storage_ecosystem')
                && $entry !== 'google_provider_storage_ecosystem') {
                $actualNames[] = $entry;
            }
        }
        sort($actualNames, SORT_STRING);
        $expectedNames = array_values(array_unique(array_merge($canonicalNames, $supplementalNames)));
        sort($expectedNames, SORT_STRING);
        sort($missingCanonical, SORT_STRING);
        sort($missingSupplemental, SORT_STRING);
        sort($missingScaffolds, SORT_STRING);
        $duplicateCanonical = count($canonicalNames) !== count(array_unique($canonicalNames));
        $duplicateSupplemental = count($supplementalNames) !== count(array_unique($supplementalNames));
        $disjoint = count(array_intersect($canonicalNames, $supplementalNames)) === 0;

        $checks = [
            'index_identity' => ($index['ecosystem_id'] ?? null) === 'GOOGLE_STORAGE_ECOSYSTEM',
            'manifest_identity' => ($manifest['ecosystem_id'] ?? null) === 'GOOGLE_STORAGE_ECOSYSTEM',
            'no_duplicate_canonical_folders' => !$duplicateCanonical,
            'supplemental_identity' => ($supplemental['ecosystem_id'] ?? null) === 'GOOGLE_STORAGE_ECOSYSTEM',
            'supplemental_classification_identity' => ($supplemental['classification'] ?? null) === 'SUPPLEMENTAL_REPOSITORY_NAMESPACES',
            'canonical_folder_count_matches' => count($folders) === ($index['category_folder_count'] ?? null),
            'supplemental_canonical_count_matches' => ($supplemental['canonical_taxonomy_index_count'] ?? null) === count($folders),
            'supplemental_count_matches' => count($supplementalRows) === ($supplemental['supplemental_folder_count'] ?? null),
            'manifest_supplemental_index_matches' => ($manifest['supplemental_index_file'] ?? null) === 'supplemental_storage_namespaces.json',
            'manifest_supplemental_count_matches' => ($manifest['supplemental_folder_count'] ?? null) === count($supplementalRows),
            'manifest_actual_folder_count_matches' => ($manifest['actual_package_folder_count'] ?? null) === count($actualNames),
            'canonical_folders_exist' => $missingCanonical === [],
            'supplemental_folders_exist' => $missingSupplemental === [],
            'supplemental_scaffolds_complete' => $missingScaffolds === [],
            'supplemental_classification_valid' => $classificationValid,
            'supplemental_paths_match_folder_names' => $pathsMatch,
            'no_duplicate_supplemental_folders' => !$duplicateSupplemental,
            'supplemental_folders_disjoint' => $disjoint,
            'actual_folder_inventory_matches' => $actualNames === $expectedNames,
        ];

        return [
            'valid' => !in_array(false, $checks, true),
            'checks' => $checks,
            'indexed_folder_count' => count($folders),
            'supplemental_folder_count' => count($supplementalRows),
            'actual_folder_count' => count($actualNames),
            'missing_category_directories' => $missingCanonical,
            'missing_supplemental_folders' => $missingSupplemental,
            'missing_supplemental_scaffolds' => $missingScaffolds,
            'unclassified_actual_folders' => array_values(array_diff($actualNames, $expectedNames)),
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
