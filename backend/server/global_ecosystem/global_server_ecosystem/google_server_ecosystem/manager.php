<?php
declare(strict_types=1);

/** Read-only metadata facade for GOOGLE SERVER ECOSYSTEM. */
final class GoogleServerEcosystemManager
{
    public const NAME = 'GOOGLE SERVER ECOSYSTEM';
    public const ROOT_PATH = 'backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem';

    private const FAMILIES = [
        'google_vpn_server_ecosystem',
        'google_vps_server_ecosystem',
        'google_cloud_server_ecosystem',
        'google_web_server_ecosystem',
        'google_cloud_web_server_ecosystem',
        'google_dedicated_server_ecosystem',
        'google_edge_server_ecosystem',
        'google_application_server_ecosystem',
        'google_database_server_ecosystem',
    ];

    public static function listFamilies(): array
    {
        $root = __DIR__;
        $families = [];
        foreach (self::FAMILIES as $folder) {
            $families[] = [
                'folder' => $folder,
                'exists' => is_dir($root . DIRECTORY_SEPARATOR . $folder),
            ];
        }
        return [
            'provider' => 'Google',
            'ecosystem' => self::NAME,
            'count' => count(array_filter($families, static fn(array $item): bool => $item['exists'])),
            'expected_count' => count(self::FAMILIES),
            'families' => $families,
        ];
    }

    public static function status(): array
    {
        $inventory = self::listFamilies();
        return [
            'provider' => 'Google',
            'layer' => 'SERVER',
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'status' => 'LOCAL_NAMESPACE_INDEX',
            'family_count' => $inventory['count'],
            'expected_family_count' => $inventory['expected_count'],
            'live_connection_verified' => false,
            'cloud_resources_created' => 0,
            'deployments_performed' => 0,
        ];
    }
}
