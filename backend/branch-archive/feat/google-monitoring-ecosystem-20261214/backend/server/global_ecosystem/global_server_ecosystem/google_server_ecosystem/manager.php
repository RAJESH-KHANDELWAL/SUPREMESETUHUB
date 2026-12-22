<?php
declare(strict_types=1);
/** Read-only metadata facade for GOOGLE SERVER ECOSYSTEM. */
final class GoogleServerEcosystemManager
{
    public const NAME = 'GOOGLE SERVER ECOSYSTEM';
    public const ROOT_PATH = 'backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem';

    private static function loadProductIndex(): array
    {
        $raw = file_get_contents(__DIR__ . DIRECTORY_SEPARATOR . 'product_ecosystem_index.json');
        $index = json_decode($raw === false ? '' : $raw, true, 512, JSON_THROW_ON_ERROR);
        if (($index['layer'] ?? null) !== 'SERVER') {
            throw new RuntimeException('Unexpected Google SERVER product index layer');
        }
        return $index;
    }

    public static function listFamilies(): array
    {
        $paths = glob(__DIR__ . DIRECTORY_SEPARATOR . 'google_*_server_ecosystem', GLOB_ONLYDIR) ?: [];
        $families = array_map(static fn(string $path): array => ['folder'=>basename($path),'path'=>$path,'exists'=>is_dir($path)], $paths);
        usort($families, static fn(array $a,array $b): int => strcmp($a['folder'],$b['folder']));
        return ['provider'=>'Google','ecosystem'=>self::NAME,'count'=>count($families),'expected_count'=>count($families),'families'=>$families];
    }

    public static function status(): array
    {
        $inventory = self::listFamilies();
        $index = self::loadProductIndex();
        $products = $index['product_ecosystems'] ?? [];
        $verified = count(array_filter($products, static fn(array $row): bool =>
            ($row['technical_mapping_status'] ?? null) === 'VERIFIED'
        ));
        return [
            'provider'=>'Google',
            'layer'=>'SERVER',
            'ecosystem'=>self::NAME,
            'root_path'=>self::ROOT_PATH,
            'status'=>'LOCAL_NAMESPACE_INDEX',
            'product_server_ecosystem_count'=>$inventory['count'],
            'family_count'=>$inventory['count'],
            'expected_family_count'=>$inventory['expected_count'],
            'product_index_count'=>$index['layer_package_count'] ?? count($products),
            'official_directory_match_count'=>$index['official_directory_match_count'] ?? 0,
            'technical_mapping_verified_count'=>$verified,
            'live_connection_verified'=>false,
            'cloud_resources_created'=>0,
            'deployments_performed'=>0
        ];
    }
}
