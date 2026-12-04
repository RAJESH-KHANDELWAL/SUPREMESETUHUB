<?php
declare(strict_types=1);
/** Read-only metadata facade for GOOGLE ENGINE ECOSYSTEM. */
final class GoogleEngineEcosystemManager
{
    public const NAME = 'GOOGLE ENGINE ECOSYSTEM';
    public const ROOT_PATH = 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem';
    public static function listChildEcosystems(): array
    {
        $paths = glob(__DIR__ . DIRECTORY_SEPARATOR . 'google_*_engine_ecosystem', GLOB_ONLYDIR) ?: [];
        $children = array_map(static fn(string $path): string => basename($path), $paths);
        sort($children, SORT_STRING);
        return ['count'=>count($children),'children'=>$children];
    }
    public static function status(): array
    {
        $inventory = self::listChildEcosystems();
        return ['provider'=>'Google','layer'=>'ENGINE','ecosystem'=>self::NAME,'root_path'=>self::ROOT_PATH,'product_ecosystem_count'=>$inventory['count'],'catalog_status'=>'LOCAL_METADATA_ONLY','live_connection_verified'=>false,'workloads_executed'=>0];
    }
    public static function normalizeOperation(array $operation): array
    {
        foreach (['operation_id','operation_type'] as $key) {
            if (!isset($operation[$key]) || !is_string($operation[$key]) || trim($operation[$key]) === '') throw new InvalidArgumentException('INVALID_ENGINE_OPERATION_' . strtoupper($key));
        }
        return ['operation_id'=>trim($operation['operation_id']),'operation_type'=>trim($operation['operation_type']),'execution_enabled'=>false];
    }
}
