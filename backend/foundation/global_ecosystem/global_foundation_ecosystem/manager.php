<?php
/** Backend Global Foundation Ecosystem PHP manager */
final class BackendGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.7.0';
    private const FOUNDATION_DOMAINS = [
        'android', 'audit', 'backup', 'core', 'database', 'dependencies',
        'file_manager', 'history', 'identity', 'operating_system',
        'rebackup', 'recovery', 'redatabase', 'registry', 'rehistory',
        'rerecovery', 'resecurity', 'restorage', 'resync', 'security',
        'storage', 'sync',
    ];

    public function health(): array {
        $root = __DIR__;
        $repositoryRoot = dirname(__DIR__, 4);
        $checks = [
            '__init__.py' => is_file($root . '/__init__.py'),
            'manager.py' => is_file($root . '/manager.py'),
            'manager.php' => is_file($root . '/manager.php'),
        ];
        $domainDetails = [];
        $present = 0;

        foreach (self::FOUNDATION_DOMAINS as $name) {
            $domainRoot = $root . '/' . $name;
            $manifestPath = $domainRoot . '/module.json';
            $manifest = is_file($manifestPath)
                ? json_decode((string) file_get_contents($manifestPath), true)
                : null;
            $rootContract = is_array($manifest) ? ($manifest['root_contract'] ?? '') : '';
            $rootContractPath = is_string($rootContract) && $rootContract !== ''
                ? $repositoryRoot . '/' . $rootContract : '';
            $rootContractExists = $rootContractPath !== '' && is_file($rootContractPath);
            $rootManifest = $rootContractExists
                ? json_decode((string) file_get_contents($rootContractPath), true) : null;
            $rootContractValid = is_array($rootManifest)
                && ($rootManifest['module_id'] ?? null) === $name
                && ($rootManifest['layer'] ?? null) === 'global_foundation'
                && ($rootManifest['scope'] ?? null) === 'global';
            $safety = is_array($manifest) ? ($manifest['safety'] ?? null) : null;
            $safetyValid = is_array($safety)
                && ($safety['secrets_in_repository'] ?? null) === false
                && ($safety['privileged_operations_require_authorization'] ?? null) === true
                && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
            $responsibilities = is_array($manifest) ? ($manifest['responsibilities'] ?? null) : null;
            $ownershipRules = is_array($manifest) ? ($manifest['ownership_rules'] ?? null) : null;
            $safety = is_array($manifest) ? ($manifest['safety'] ?? null) : null;
            $manifestValid = is_array($manifest)
                && ($manifest['module_id'] ?? null) === $name
                && ($manifest['layer'] ?? null) === 'backend_foundation'
                && ($manifest['scope'] ?? null) === 'backend'
                && $rootContractExists
                && $rootContractValid
                && $safetyValid
                && is_array($responsibilities) && count($responsibilities) > 0
                && is_array($ownershipRules) && count($ownershipRules) > 0
                && is_array($safety);

            $package = $domainRoot . '/global_ecosystem/global_' . $name . '_ecosystem';
            $exists = is_dir($package);
            $present += $exists ? 1 : 0;
            $files = [
                'README.md' => is_file($package . '/README.md'),
                '__init__.py' => is_file($package . '/__init__.py'),
                'manager.py' => is_file($package . '/manager.py'),
                'manager.php' => is_file($package . '/manager.php'),
            ];
            $domainDetails[$name] = [
                'module_manifest' => is_file($manifestPath),
                'module_manifest_valid' => $manifestValid,
                'root_contract_exists' => $rootContractExists,
                'root_contract_valid' => $rootContractValid,
                'safety_valid' => $safetyValid,
            ] + $files;

            $checks['domain_' . $name] = $exists;
            $checks['domain_' . $name . '_module_manifest'] = is_file($manifestPath);
            $checks['domain_' . $name . '_module_manifest_valid'] = $manifestValid;
            $checks['domain_' . $name . '_root_contract_valid'] = $rootContractValid;
            $checks['domain_' . $name . '_safety_valid'] = $safetyValid;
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
