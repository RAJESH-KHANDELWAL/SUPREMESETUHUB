<?php
declare(strict_types=1);

namespace SupremeSetuHub\GlobalEcosystem\PHP\Google;

final class GooglePhpEcosystemManager
{
    public const NAME = 'GOOGLE PHP ECOSYSTEM';

    private const PACKAGES = [
        'google/apiclient',
        'google/cloud-storage',
        'google/cloud-bigquery',
        'google/cloud-firestore',
    ];

    /** @return array<string, mixed> */
    public function inventory(): array
    {
        $installed = [];
        foreach (self::PACKAGES as $package) {
            $installed[$package] = class_exists('Composer\InstalledVersions')
                ? \Composer\InstalledVersions::isInstalled($package)
                : false;
        }

        return [
            'name' => self::NAME,
            'language' => 'php',
            'packages' => $installed,
            'installed_package_count' => count(array_filter($installed)),
            'package_count' => count($installed),
            'live_google_connection_verified' => false,
        ];
    }

    /** @return array<string, mixed> */
    public function health(): array
    {
        $inventory = $this->inventory();
        return [
            'name' => self::NAME,
            'healthy' => true,
            'checks' => [
                'offline_inventory' => true,
                'no_implicit_credentials' => true,
                'no_network_side_effects' => true,
            ],
            'live_google_connection_verified' => $inventory['live_google_connection_verified'],
            'installed_package_count' => $inventory['installed_package_count'],
        ];
    }
}
