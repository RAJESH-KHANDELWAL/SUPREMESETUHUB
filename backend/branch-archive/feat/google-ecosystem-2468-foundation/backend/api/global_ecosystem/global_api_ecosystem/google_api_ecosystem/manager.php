<?php
declare(strict_types=1);

/**
 * PHP interoperability facade for the Google API ecosystem catalog.
 * This facade describes local catalog metadata; it does not authenticate to
 * Google or claim that any remote API is reachable.
 */
final class GoogleApiEcosystemManager
{
    public const NAME = 'GOOGLE API ECOSYSTEM';
    public const ROOT_PATH = 'backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem';

    public static function status(): array
    {
        return [
            'provider' => 'Google',
            'layer' => 'API',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'live_connection_verified' => false,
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
