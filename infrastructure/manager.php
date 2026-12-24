<?php
/** Root Infrastructure manager for the six direct layer connections. */
final class RepositoryInfrastructureManager {
    public const NAME = 'REPOSITORY INFRASTRUCTURE';
    public const VERSION = '1.1.0';

    private const CONNECTIONS = [
        'backend_infrastructure_to_root_infrastructure_connected',
        'root_infrastructure_to_backend_infrastructure_connected',
        'frontend_infrastructure_to_root_infrastructure_connected',
        'root_infrastructure_to_frontend_infrastructure_connected',
        'backend_infrastructure_to_frontend_infrastructure_connected',
        'frontend_infrastructure_to_backend_infrastructure_connected',
    ];

    public function health(): array {
        $root = __DIR__;
        $checks = ['package_init' => is_file($root.'/__init__.py')];
        foreach (self::CONNECTIONS as $folder) {
            $base = $root.'/'.$folder;
            $checks[$folder.'_directory'] = is_dir($base);
            $checks[$folder.'_python'] = is_file($base.'/'.$folder.'.py');
            $checks[$folder.'_php'] = is_file($base.'/'.$folder.'.php');
        }
        $healthy = !in_array(false, $checks, true);
        $pythonCount = 0;
        $phpCount = 0;
        foreach (self::CONNECTIONS as $folder) {
            $pythonCount += $checks[$folder.'_python'] ? 1 : 0;
            $phpCount += $checks[$folder.'_php'] ? 1 : 0;
        }
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $healthy ? 'READY' : 'INCOMPLETE',
            'checks' => $checks,
            'healthy' => $healthy,
            'connection_count' => count(self::CONNECTIONS),
            'python_file_count' => $pythonCount,
            'php_file_count' => $phpCount,
            'global_ecosystem_modified' => false,
        ];
    }
}

if (PHP_SAPI === 'cli' && realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    $report = (new RepositoryInfrastructureManager())->health();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
