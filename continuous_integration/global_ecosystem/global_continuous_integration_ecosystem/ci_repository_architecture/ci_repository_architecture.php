<?php
/** Canonical Repository PHP CI validating all six directional CI connections. */
$root = dirname(__DIR__, 4);
require_once $root.'/foundation/manager.php';
require_once $root.'/infrastructure/manager.php';
require_once $root.'/continuous_integration/root_continuous_integration_backend_continuous_integration_connect.php';
require_once $root.'/continuous_integration/backend_continuous_integration_root_continuous_integration_connect.php';
require_once $root.'/continuous_integration/root_continuous_integration_frontend_continuous_integration_connect.php';
require_once $root.'/continuous_integration/frontend_continuous_integration_root_continuous_integration_connect.php';
require_once $root.'/continuous_integration/backend_continuous_integration_frontend_continuous_integration_connect.php';
require_once $root.'/continuous_integration/frontend_continuous_integration_backend_continuous_integration_connect.php';

function run_repository_architecture_ci(): array {
    $reports = [
        'repository_foundation' => (new RepositoryFoundationManager())->health(),
        'repository_infrastructure' => (new RepositoryInfrastructureManager())->health(),
        'root_to_backend' => root_continuous_integration_backend_continuous_integration_connect(),
        'backend_to_root' => backend_continuous_integration_root_continuous_integration_connect(),
        'root_to_frontend' => root_continuous_integration_frontend_continuous_integration_connect(),
        'frontend_to_root' => frontend_continuous_integration_root_continuous_integration_connect(),
        'backend_to_frontend' => backend_continuous_integration_frontend_continuous_integration_connect(),
        'frontend_to_backend' => frontend_continuous_integration_backend_continuous_integration_connect(),
    ];
    $checks = [];
    foreach ($reports as $name=>$report) { $checks[$name] = (bool)($report['healthy'] ?? $report['connected'] ?? false); }
    $healthy = !in_array(false, $checks, true);
    return [
        'name'=>'THREE-LAYER REPOSITORY ARCHITECTURE PHP CI',
        'scope'=>['repository','backend','frontend'],
        'connection_directions'=>['root_to_backend','backend_to_root','root_to_frontend','frontend_to_root','backend_to_frontend','frontend_to_backend'],
        'status'=>$healthy?'PASS':'FAIL','checks'=>$checks,'reports'=>$reports,
        'healthy'=>$healthy,'provider_operations_enabled'=>false
    ];
}
if (basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    $report = run_repository_architecture_ci();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
