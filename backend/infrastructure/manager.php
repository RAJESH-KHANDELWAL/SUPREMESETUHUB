<?php
/** Backend Infrastructure structural health manager aligned with Root Infrastructure. */
final class BackendInfrastructureManager {
    public const NAME = 'BACKEND INFRASTRUCTURE';
    public const VERSION = '1.4.0';

    private const CONNECTIONS = [
        'backend_infrastructure_to_root_infrastructure_connected',
        'root_infrastructure_to_backend_infrastructure_connected',
        'frontend_infrastructure_to_root_infrastructure_connected',
        'root_infrastructure_to_frontend_infrastructure_connected',
        'backend_infrastructure_to_frontend_infrastructure_connected',
        'frontend_infrastructure_to_backend_infrastructure_connected'
    ];

    private const MODULES = [
        '__init__.py', 'controller.py', 'repository.py', 'service.py', 'hostinger_catalog.py'
    ];

    public function health(): array {
        $root = __DIR__;
        $repositoryRoot = dirname(dirname($root));
        $contractPath = $root . '/architecture_contract.json';
        $contract = [];
        if (is_file($contractPath)) {
            $decoded = json_decode((string) file_get_contents($contractPath), true);
            if (is_array($decoded)) { $contract = $decoded; }
        }

        $checks = [
            'package_init' => is_file($root . '/__init__.py'),
            'readme' => is_file($root . '/README.md'),
            'architecture_contract' => is_file($contractPath),
            'architecture_contract_valid' =>
                ($contract['layer'] ?? null) === 'backend'
                && ($contract['parent_contract'] ?? null) === 'infrastructure/architecture_contract.json',
            'root_infrastructure_manager_python' => is_file($repositoryRoot . '/infrastructure/manager.py'),
            'root_infrastructure_manager_php' => is_file($repositoryRoot . '/infrastructure/manager.php'),
            'repository_python_category' => is_dir($repositoryRoot . '/py'),
            'repository_php_category' => is_dir($repositoryRoot . '/php'),
            'backend_python_category' => is_dir($repositoryRoot . '/backend/py'),
            'backend_php_category' => is_dir($repositoryRoot . '/backend/php'),
            'global_ecosystem_entry_manager_python' => is_file($root . '/global_ecosystem/manager.py'),
            'global_ecosystem_entry_manager_php' => is_file($root . '/global_ecosystem/manager.php'),
            'global_ecosystem_manager_python' => is_file($root . '/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
            'global_ecosystem_manager_php' => is_file($root . '/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
            'backend_global_hostinger_api' => is_file($repositoryRoot . '/backend/global_ecosystem/global_hosting_ecosystem/hostinger_api.py'),
            'backend_global_nsfwinfra' => is_file($repositoryRoot . '/backend/global_ecosystem/nsfwinfra_ecosystem/nsfwinfra.py')
        ];

        $modules = $root . '/global_ecosystem/global_infrastructure_ecosystem/modules';
        foreach (self::MODULES as $filename) {
            $checks['canonical_module_' . $filename] = is_file($modules . '/' . $filename);
        }

        $declared = $contract['connections'] ?? [];
        $expectedKeys = [
            'backend_to_root', 'root_to_backend', 'frontend_to_root',
            'root_to_frontend', 'backend_to_frontend', 'frontend_to_backend'
        ];
        $actualKeys = array_keys($declared);
        sort($expectedKeys);
        sort($actualKeys);
        $checks['contract_has_six_connections'] = count($declared) === count(self::CONNECTIONS)
            && $actualKeys === $expectedKeys;

        $present = 0;
        $pythonCount = 0;
        $phpCount = 0;
        foreach (self::CONNECTIONS as $folder) {
            $base = $root . '/' . $folder;
            $checks[$folder . '_directory'] = is_dir($base);
            $checks[$folder . '_python'] = is_file($base . '/' . $folder . '.py');
            $checks[$folder . '_php'] = is_file($base . '/' . $folder . '.php');
            $pythonCount += $checks[$folder . '_python'] ? 1 : 0;
            $phpCount += $checks[$folder . '_php'] ? 1 : 0;
            if ($checks[$folder . '_directory'] && $checks[$folder . '_python'] && $checks[$folder . '_php']) {
                $present++;
            }
        }

        $healthy = !in_array(false, $checks, true);
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $healthy ? 'READY' : 'INCOMPLETE',
            'expected_connection_count' => count(self::CONNECTIONS),
            'present_connection_count' => $present,
            'python_file_count' => $pythonCount,
            'php_file_count' => $phpCount,
            'checks' => $checks,
            'healthy' => $healthy,
            'provider_operations_enabled' => false,
            'runtime_connectivity_verified' => false
        ];
    }
}

if (PHP_SAPI === 'cli' && realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    $report = (new BackendInfrastructureManager())->health();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
