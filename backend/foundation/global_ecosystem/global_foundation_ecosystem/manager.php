<?php
/** Backend Global Foundation Ecosystem PHP manager */
final class BackendGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.5.0';
    private const FOUNDATION_DOMAINS = [
        'android', 'audit', 'backup', 'core', 'database', 'dependencies',
        'file_manager', 'history', 'identity', 'operating_system',
        'rebackup', 'recovery', 'redatabase', 'registry', 'rehistory',
        'rerecovery', 'resecurity', 'restorage', 'resync', 'security',
        'storage', 'sync',
    ];

    public function health(): array {
        $root = __DIR__;
        $checks = [
            '__init__.py' => is_file($root . '/__init__.py'),
            'manager.py' => is_file($root . '/manager.py'),
            'manager.php' => is_file($root . '/manager.php'),
        ];
        $domainDetails = [];
        $present = 0;

        foreach (self::FOUNDATION_DOMAINS as $name) {
            $package = $root . '/' . $name . '/global_ecosystem/global_' . $name . '_ecosystem';
            $exists = is_dir($package);
            $present += $exists ? 1 : 0;
            $files = [
                'README.md' => is_file($package . '/README.md'),
                '__init__.py' => is_file($package . '/__init__.py'),
                'manager.py' => is_file($package . '/manager.py'),
                'manager.php' => is_file($package . '/manager.php'),
            ];
            $domainDetails[$name] = $files;
            $checks['domain_' . $name] = $exists;
            $checks['domain_' . $name . '_package_init'] = $files['__init__.py'];
            $checks['domain_' . $name . '_python_manager'] = $files['manager.py'];
            $checks['domain_' . $name . '_php_manager'] = $files['manager.php'];
        }

        $healthy = !in_array(false, $checks, true);
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $healthy ? 'READY' : 'INCOMPLETE',
            'expected_domain_count' => count(self::FOUNDATION_DOMAINS),
            'present_domain_count' => $present,
            'implementation_status' => 'MIXED_INTEGRATION_AND_SCAFFOLD',
            'provider_operations_enabled' => false,
            'domain_files' => $domainDetails,
            'checks' => $checks,
            'healthy' => $healthy,
        ];
    }
}
