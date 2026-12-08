<?php
declare(strict_types=1);
/** Read-only metadata facade for GOOGLE ENGINE ECOSYSTEM. */
final class GoogleEngineEcosystemManager
{
    public const NAME = 'GOOGLE ENGINE ECOSYSTEM';
    public const PROVIDER = 'Google';
    public const ROOT_PATH = 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem';
    private const MAPPING_STATUSES = [
        'NOT_YET_VERIFIED',
        'OFFICIAL_TECHNICAL_EVIDENCE_FOUND',
        'REPOSITORY_CONTRACT_ONLY',
        'LIVE_INTEGRATION_VERIFIED',
        'NO_PUBLIC_API_DOCUMENTED',
        'PRODUCT_RETIRED_OR_MERGED',
    ];

    public static function validateProductIndex(array $data): array
    {
        foreach ([
            'schema_version',
            'provider',
            'layer',
            'layer_package_count',
            'official_directory_match_count',
            'canonical_core_product_count',
            'supplemental_engine_namespace_count',
            'product_ecosystems',
        ] as $field) {
            if (!array_key_exists($field, $data)) {
                throw new UnexpectedValueException('ENGINE_PRODUCT_INDEX_MISSING_FIELD:' . $field);
            }
        }
        if (!is_string($data['schema_version']) || trim($data['schema_version']) === '') {
            throw new UnexpectedValueException('ENGINE_PRODUCT_INDEX_SCHEMA_VERSION_REQUIRED');
        }
        if ($data['provider'] !== self::PROVIDER || $data['layer'] !== 'ENGINE') {
            throw new UnexpectedValueException('INVALID_GOOGLE_ENGINE_PRODUCT_INDEX_IDENTITY');
        }
        foreach (['layer_package_count', 'official_directory_match_count', 'canonical_core_product_count', 'supplemental_engine_namespace_count'] as $field) {
            if (!is_int($data[$field]) || $data[$field] < 0) {
                throw new UnexpectedValueException('INVALID_ENGINE_PRODUCT_INDEX_COUNT:' . $field);
            }
        }
        // Validate the collection shape before semantic count constraints so malformed
        // associative maps receive the stable list-contract error first.
        $products = $data['product_ecosystems'];
        if (!is_array($products)) {
            throw new UnexpectedValueException('ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST');
        }
        $expectedProductKeys = $products === [] ? [] : range(0, count($products) - 1);
        if (array_keys($products) !== $expectedProductKeys) {
            throw new UnexpectedValueException('ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST');
        }
        if ($data['official_directory_match_count'] > $data['layer_package_count']) {
            throw new UnexpectedValueException('ENGINE_OFFICIAL_DIRECTORY_MATCH_COUNT_EXCEEDS_PACKAGE_COUNT');
        }
        if (count($products) !== $data['layer_package_count']) {
            throw new UnexpectedValueException('ENGINE_PRODUCT_INDEX_COUNT_MISMATCH');
        }
        $productIds = [];
        $folders = [];
        $supplementalCount = 0;
        $requiredProductFields = [
            'product_id', 'product_name', 'folder', 'path',
            'technical_mapping_status', 'live_connection_verified',
        ];
        foreach ($products as $position => $row) {
            if (!is_array($row)) {
                throw new UnexpectedValueException('ENGINE_PRODUCT_ROW_MUST_BE_AN_OBJECT:' . $position);
            }
            foreach ($requiredProductFields as $field) {
                if (!array_key_exists($field, $row)) {
                    throw new UnexpectedValueException('ENGINE_PRODUCT_ROW_MISSING_FIELD:' . $position . ':' . $field);
                }
            }
            $productId = $row['product_id'];
            $productName = $row['product_name'];
            $folder = $row['folder'];
            $path = $row['path'];
            if (!is_string($productId) || trim($productId) === '' || $productId !== trim($productId)) {
                throw new UnexpectedValueException('ENGINE_PRODUCT_ID_REQUIRED:' . $position);
            }
            if (!is_string($productName) || trim($productName) === '') {
                throw new UnexpectedValueException('ENGINE_PRODUCT_NAME_REQUIRED:' . $position);
            }
            if (!is_string($path) || trim($path) === '') {
                throw new UnexpectedValueException('ENGINE_PRODUCT_PATH_REQUIRED:' . $position);
            }
            if (!is_string($folder) || preg_match('/^[a-z0-9_]+$/D', $folder) !== 1
                || !str_starts_with($folder, 'google_') || !str_ends_with($folder, '_engine_ecosystem')) {
                throw new UnexpectedValueException('INVALID_ENGINE_PRODUCT_FOLDER:' . $position);
            }
            $expectedPath = 'backend/engine/global_ecosystem/global_engine_ecosystem/'
                . 'google_engine_ecosystem/' . $folder;
            if ($path !== $expectedPath) {
                throw new UnexpectedValueException('ENGINE_PRODUCT_PATH_FOLDER_MISMATCH:' . $productId);
            }
            if (isset($productIds[$productId])) {
                throw new UnexpectedValueException('DUPLICATE_ENGINE_PRODUCT_ID:' . $productId);
            }
            if (isset($folders[$folder])) {
                throw new UnexpectedValueException('DUPLICATE_ENGINE_PRODUCT_FOLDER:' . $folder);
            }
            $status = $row['technical_mapping_status'];
            if (!is_string($status) || !in_array($status, self::MAPPING_STATUSES, true)) {
                throw new UnexpectedValueException('INVALID_ENGINE_TECHNICAL_MAPPING_STATUS:' . $position);
            }
            $live = $row['live_connection_verified'];
            if (!is_bool($live)) {
                throw new UnexpectedValueException('ENGINE_LIVE_CONNECTION_FLAG_MUST_BE_BOOLEAN:' . $position);
            }
            if (($status === 'LIVE_INTEGRATION_VERIFIED') !== $live) {
                throw new UnexpectedValueException('ENGINE_LIVE_CONNECTION_STATUS_MISMATCH:' . $position);
            }
            $inventoryClass = $row['inventory_class'] ?? null;
            if ($inventoryClass === 'SUPPLEMENTAL_ENGINE_NAMESPACE') {
                $supplementalCount++;
                if (!str_starts_with($productId, 'engine_extension_')) {
                    throw new UnexpectedValueException('INVALID_ENGINE_SUPPLEMENTAL_PRODUCT_ID:' . $productId);
                }
            } elseif ($inventoryClass !== null) {
                throw new UnexpectedValueException('INVALID_ENGINE_INVENTORY_CLASS:' . $productId);
            } elseif (str_starts_with($productId, 'engine_extension_')) {
                throw new UnexpectedValueException('ENGINE_SUPPLEMENTAL_PRODUCT_MISSING_CLASSIFICATION:' . $productId);
            }
            $productIds[$productId] = true;
            $folders[$folder] = true;
        }
        if ($supplementalCount !== $data['supplemental_engine_namespace_count']) {
            throw new UnexpectedValueException('ENGINE_SUPPLEMENTAL_NAMESPACE_COUNT_MISMATCH');
        }
        $canonicalCount = count($products) - $supplementalCount;
        if ($canonicalCount !== $data['canonical_core_product_count']) {
            throw new UnexpectedValueException('ENGINE_CANONICAL_CORE_PRODUCT_COUNT_MISMATCH');
        }
        if ($canonicalCount + $supplementalCount !== $data['layer_package_count']) {
            throw new UnexpectedValueException('ENGINE_INVENTORY_CLASS_COUNTS_DO_NOT_RECONCILE');
        }
        return $data;
    }

    private static function loadProductIndex(): array
    {
        $path = __DIR__ . DIRECTORY_SEPARATOR . 'product_ecosystem_index.json';
        $contents = file_get_contents($path);
        if ($contents === false) {
            throw new UnexpectedValueException('GOOGLE_ENGINE_PRODUCT_INDEX_UNREADABLE');
        }

        // Preserve JSON object/list distinctions before decoding into PHP arrays.
        // Associative decoding alone turns both JSON objects and arrays into arrays.
        $shape = json_decode($contents, false, 512, JSON_THROW_ON_ERROR);
        if (!$shape instanceof stdClass) {
            throw new UnexpectedValueException('INVALID_GOOGLE_ENGINE_PRODUCT_INDEX');
        }
        if (!isset($shape->product_ecosystems) || !is_array($shape->product_ecosystems)) {
            throw new UnexpectedValueException('ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST');
        }
        foreach ($shape->product_ecosystems as $position => $row) {
            if (!$row instanceof stdClass) {
                throw new UnexpectedValueException('ENGINE_PRODUCT_ROW_MUST_BE_AN_OBJECT:' . $position);
            }
        }

        $data = json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($data)) {
            throw new UnexpectedValueException('INVALID_GOOGLE_ENGINE_PRODUCT_INDEX');
        }
        return self::validateProductIndex($data);
    }

    public static function listChildEcosystems(): array
    {
        $paths = glob(__DIR__ . DIRECTORY_SEPARATOR . 'google_*_engine_ecosystem', GLOB_ONLYDIR) ?: [];
        $children = array_map(static fn(string $path): string => basename($path), $paths);
        sort($children, SORT_STRING);
        return [
            'provider' => self::PROVIDER,
            'count' => count($children),
            'children' => $children,
        ];
    }

    public static function listProducts(mixed $status = null): array
    {
        if ($status !== null && (!is_string($status) || !in_array($status, self::MAPPING_STATUSES, true))) {
            throw new InvalidArgumentException('INVALID_ENGINE_TECHNICAL_MAPPING_STATUS');
        }
        $rows = self::loadProductIndex()['product_ecosystems'];
        if ($status === null) {
            return $rows;
        }
        return array_values(array_filter(
            $rows,
            static fn(array $row): bool => ($row['technical_mapping_status'] ?? null) === $status
        ));
    }

    public static function status(): array
    {
        $inventory = self::listChildEcosystems();
        $index = self::loadProductIndex();
        $products = $index['product_ecosystems'];
        $mappingStatusCounts = array_fill_keys(self::MAPPING_STATUSES, 0);
        foreach ($products as $row) {
            $mappingStatus = $row['technical_mapping_status'] ?? null;
            if (is_string($mappingStatus) && array_key_exists($mappingStatus, $mappingStatusCounts)) {
                $mappingStatusCounts[$mappingStatus]++;
            }
        }
        $verifiedCount = $mappingStatusCounts['OFFICIAL_TECHNICAL_EVIDENCE_FOUND']
            + $mappingStatusCounts['LIVE_INTEGRATION_VERIFIED'];
        $pendingCount = $mappingStatusCounts['NOT_YET_VERIFIED'];
        $repositoryContractOnlyCount = $mappingStatusCounts['REPOSITORY_CONTRACT_ONLY'];
        $noPublicApiDocumentedCount = $mappingStatusCounts['NO_PUBLIC_API_DOCUMENTED'];
        $productRetiredOrMergedCount = $mappingStatusCounts['PRODUCT_RETIRED_OR_MERGED'];
        $liveCount = count(array_filter(
            $products,
            static fn(array $row): bool => ($row['live_connection_verified'] ?? false) === true
        ));

        return [
            'provider' => self::PROVIDER,
            'layer' => 'ENGINE',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'status' => 'LOCAL_METADATA_AND_DISPATCH_BOUNDARY',
            'engine_descriptor_count' => 1,
            'product_ecosystem_count' => $inventory['count'],
            'child_ecosystem_count' => $inventory['count'],
            'product_index_count' => $index['layer_package_count'] ?? count($products),
            'canonical_core_product_count' => $index['canonical_core_product_count'] ?? 0,
            'supplemental_engine_namespace_count' => $index['supplemental_engine_namespace_count'] ?? 0,
            'official_directory_match_count' => $index['official_directory_match_count'] ?? 0,
            'technical_mapping_status_counts' => $mappingStatusCounts,
            'technical_mapping_verified_count' => $verifiedCount,
            'technical_mapping_pending_count' => $pendingCount,
            'repository_contract_only_count' => $repositoryContractOnlyCount,
            'no_public_api_documented_count' => $noPublicApiDocumentedCount,
            'product_retired_or_merged_count' => $productRetiredOrMergedCount,
            'no_public_api_or_retired_count' => $noPublicApiDocumentedCount + $productRetiredOrMergedCount,
            'technical_mapping_counts_reconcile' => (
                $verifiedCount + $pendingCount + $repositoryContractOnlyCount
                + $noPublicApiDocumentedCount + $productRetiredOrMergedCount
                === ($index['layer_package_count'] ?? count($products))
            ),
            'live_connection_verified_count' => $liveCount,
            'registered_runtime_item_count' => null,
            'runtime_registry_available' => false,
            'live_connection_verified' => $liveCount > 0,
            'remote_workloads_executed' => 0,
        ];
    }

    public static function normalizeOperation(array $operation): array
    {
        foreach (['operation_id', 'operation_type'] as $key) {
            if (!isset($operation[$key]) || !is_string($operation[$key]) || trim($operation[$key]) === '') {
                throw new InvalidArgumentException('INVALID_ENGINE_OPERATION_' . strtoupper($key));
            }
        }
        return [
            'operation_id' => trim($operation['operation_id']),
            'operation_type' => trim($operation['operation_type']),
            'execution_enabled' => false,
        ];
    }
}
