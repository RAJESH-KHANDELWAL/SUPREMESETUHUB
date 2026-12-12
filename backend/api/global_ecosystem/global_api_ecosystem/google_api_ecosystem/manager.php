<?php
declare(strict_types=1);

/**
 * PHP interoperability facade for the Google API ecosystem catalog.
 * Mirrors the provider-level Python status metadata. Counts are the current
 * canonical catalog snapshot and must be updated with that catalog.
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

    public static function status(): array
    {
        return [
            'success' => true,
            'provider' => self::PROVIDER,
            'layer' => self::LAYER,
            'name' => self::NAME,
            'ecosystem' => self::NAME,
            'status' => self::CATALOG_STATUS,
            'root_path' => self::ROOT_PATH,
            'api_count' => self::PRODUCT_COUNT,
            'product_count' => self::PRODUCT_COUNT,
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
