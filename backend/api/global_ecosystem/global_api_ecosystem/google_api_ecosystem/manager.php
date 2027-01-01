<?php
declare(strict_types=1);

/**
 * PHP interoperability facade for the Google API ecosystem catalog.
 * Mirrors the provider-level Python status metadata. Both languages read the same product index.
 * This facade does not authenticate to Google or claim remote connectivity.
 */
final class GoogleApiEcosystemManager
{
    public const NAME = 'GOOGLE API ECOSYSTEM';
    public const PROVIDER = 'Google';
    public const LAYER = 'API';
    public const ROOT_PATH = 'backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem';
    public const CATALOG_STATUS = 'ADAPTER_SCAFFOLDS_AVAILABLE_NOT_LIVE_VERIFIED';
    public const PRODUCT_COUNT = 129;
    public const API_FAMILY_COUNT = 23;

    public static function listProducts(): array
    {
        $json = file_get_contents(__DIR__ . '/product_ecosystem_index.json');
        if ($json === false) {
            throw new RuntimeException('Missing Google API inventory');
        }
        $index = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
        $rows = $index['product_ecosystems'] ?? null;
        if (($index['provider'] ?? null) !== 'google' || !is_array($rows) || !$rows
            || count($rows) !== ($index['source_offering_count'] ?? null)
            || count($rows) !== self::PRODUCT_COUNT) {
            throw new UnexpectedValueException('Invalid Google API inventory');
        }
        foreach (['product_id', 'api_folder'] as $key) {
            if (count(array_unique(array_column($rows, $key))) !== count($rows)) {
                throw new UnexpectedValueException('Invalid Google API ' . $key);
            }
        }
        return ['success' => true, 'count' => count($rows), 'products' => $rows];
    }

    public static function status(): array
    {
        $count = self::listProducts()['count'];
        return [
            'success' => true,
            'provider' => self::PROVIDER,
            'layer' => self::LAYER,
            'name' => self::NAME,
            'ecosystem' => self::NAME,
            'status' => self::CATALOG_STATUS,
            'root_path' => self::ROOT_PATH,
            'api_count' => $count,
            'product_count' => $count,
            'api_family_count' => self::API_FAMILY_COUNT,
            'adapter_family_count' => self::API_FAMILY_COUNT,
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
            'remote_requests_performed' => 0,
        ];
    }

    public static function normalizeApiRecord(array $record): array
    {
        foreach (['api_id', 'name', 'status'] as $required) {
            if (!isset($record[$required]) || !is_string($record[$required]) || trim($record[$required]) === '') {
                throw new InvalidArgumentException('INVALID_API_RECORD_' . strtoupper($required));
            }
        }
        return [
            'api_id' => trim($record['api_id']),
            'name' => trim($record['name']),
            'status' => trim($record['status']),
            'documentation_url' => isset($record['documentation_url']) ? trim((string) $record['documentation_url']) : null,
        ];
    }
}
