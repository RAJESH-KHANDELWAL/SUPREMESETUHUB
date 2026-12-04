<?php
declare(strict_types=1);

/**
 * PHP metadata facade for GOOGLE ENGINE ECOSYSTEM.
 * This reports local catalog state only; it does not execute Google workloads.
 */
final class GoogleEngineEcosystemManager
{
    public const NAME = 'GOOGLE ENGINE ECOSYSTEM';
    public const ROOT_PATH = 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem';

    public static function status(): array
    {
        return [
            'provider' => 'Google',
            'layer' => 'ENGINE',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'catalog_status' => 'LOCAL_METADATA_ONLY',
            'live_connection_verified' => false,
            'workloads_executed' => 0,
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
