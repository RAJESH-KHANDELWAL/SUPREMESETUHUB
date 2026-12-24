<?php
/**
 * ci_root_infrastructure_to_frontend_infrastructure_connected CI connection validator.
 */
declare(strict_types=1);

const CONNECTION_NAME = 'CI_ROOT_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED';
const CONNECTION_DIRECTION = 'root_to_frontend';
const CONNECTION_ECOSYSTEM = 'infrastructure';
const CI_AREA = 'frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem';

function repository_root(): string
{
    $directory = __DIR__;
    while ($directory !== dirname($directory)) {
        if (is_dir($directory . '/frontend') && is_dir($directory . '/foundation')) {
            return $directory;
        }
        $directory = dirname($directory);
    }
    throw new RuntimeException('Repository root for infrastructure connection was not found');
}

function connect(): array
{
    $root = repository_root();
    $checks = [
        'root_infrastructure_ecosystem' => is_dir($root . '/infrastructure'),
        'frontend_infrastructure_ecosystem' => is_dir($root . '/frontend/infrastructure'),
        'frontend_manager_py' => is_file($root . '/frontend/infrastructure/manager.py'),
        'frontend_manager_php' => is_file($root . '/frontend/infrastructure/manager.php'),
        'frontend_global_ci_area' => is_dir($root . '/frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem')
    ];
    return [
        'name' => CONNECTION_NAME,
        'direction' => CONNECTION_DIRECTION,
        'ecosystem' => CONNECTION_ECOSYSTEM,
        'area' => CI_AREA,
        'checks' => $checks,
        'connected' => !in_array(false, $checks, true),
    ];
}

if (PHP_SAPI === 'cli') {
    $report = connect();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
    exit($report['connected'] ? 0 : 1);
}
