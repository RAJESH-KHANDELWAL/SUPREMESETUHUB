<?php
declare(strict_types=1);
/** Read-only metadata facade for GOOGLE SERVER ECOSYSTEM. */
final class GoogleServerEcosystemManager
{
    public const NAME = 'GOOGLE SERVER ECOSYSTEM';
    public const ROOT_PATH = 'backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem';
    public static function listFamilies(): array
    {
        $paths = glob(__DIR__ . DIRECTORY_SEPARATOR . 'google_*_server_ecosystem', GLOB_ONLYDIR) ?: [];
        $families = array_map(static fn(string $path): array => ['folder'=>basename($path),'exists'=>is_dir($path)], $paths);
        usort($families, static fn(array $a,array $b): int => strcmp($a['folder'],$b['folder']));
        return ['provider'=>'Google','ecosystem'=>self::NAME,'count'=>count($families),'expected_count'=>count($families),'families'=>$families];
    }
    public static function status(): array
    {
        $inventory = self::listFamilies();
        return ['provider'=>'Google','layer'=>'SERVER','ecosystem'=>self::NAME,'root_path'=>self::ROOT_PATH,'status'=>'LOCAL_NAMESPACE_INDEX','product_server_ecosystem_count'=>$inventory['count'],'family_count'=>$inventory['count'],'expected_family_count'=>$inventory['expected_count'],'live_connection_verified'=>false,'cloud_resources_created'=>0,'deployments_performed'=>0];
    }
}
