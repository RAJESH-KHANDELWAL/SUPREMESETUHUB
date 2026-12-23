<?php
/** Backend PHP CI: managers plus bidirectional Root and Frontend CI handshakes. */
$root = dirname(__DIR__, 2);
require_once $root.'/backend/foundation/manager.php';
require_once $root.'/backend/infrastructure/manager.php';
require_once $root.'/backend/foundation/backend_foundation_frontend_foundation_connect.php';
require_once $root.'/backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.php';
require_once $root.'/continuous_integration/backend_continuous_integration_root_continuous_integration_connect.php';
require_once $root.'/continuous_integration/backend_continuous_integration_frontend_continuous_integration_connect.php';

function run_backend_layer_ci(): array {
    $reports = [
        'backend_foundation' => (new BackendFoundationManager())->health(),
        'backend_infrastructure' => (new BackendInfrastructureManager())->health(),
        'foundation_connection' => backend_foundation_frontend_foundation_connect(),
        'infrastructure_connection' => (new BackendInfrastructureFrontendInfrastructureConnector())->connect(),
        'root_ci_connection' => backend_continuous_integration_root_continuous_integration_connect(),
        'frontend_ci_connection' => backend_continuous_integration_frontend_continuous_integration_connect(),
    ];
    $checks = [];
    foreach ($reports as $name=>$report) { $checks[$name] = (bool)($report['healthy'] ?? $report['connected'] ?? false); }
    $healthy = !in_array(false,$checks,true);
    return ['name'=>'BACKEND LAYER PHP CI','status'=>$healthy?'PASS':'FAIL','checks'=>$checks,'reports'=>$reports,'healthy'=>$healthy];
}
if (basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    $report = run_backend_layer_ci();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
