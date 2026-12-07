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
    ];

    private static function loadProductIndex(): array
    {
        $path = __DIR__ . DIRECTORY_SEPARATOR . 'product_ecosystem_index.json';
        $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($data) || !isset($data['product_ecosystems']) || !is_array($data['product_ecosystems'])) {
            throw new UnexpectedValueException('INVALID_GOOGLE_ENGINE_PRODUCT_INDEX');
        }
        return $data;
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

    public static function listProducts(?string $status = null): array
    {
        if ($status !== null && !in_array($status, self::MAPPING_STATUSES, true)) {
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
            'technical_mapping_counts_reconcile' => (
                $verifiedCount + $pendingCount + $repositoryContractOnlyCount
                === ($index['layer_package_count'] ?? count($products))
            ),
            'live_connection_verified_count' => $liveCount,
            'registered_runtime_item_count' => 0,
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
