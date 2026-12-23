<?php
/** Frontend PHP CI: managers plus bidirectional Root and Backend CI handshakes. */
$root = dirname(__DIR__, 2);
require_once $root.'/frontend/foundation/manager.php';
require_once $root.'/frontend/infrastructure/manager.php';
require_once $root.'/frontend/foundation/frontend_foundation_backend_foundation_connect.php';
require_once $root.'/frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.php';
require_once $root.'/continuous_integration/frontend_continuous_integration_root_continuous_integration_connect.php';
require_once $root.'/continuous_integration/frontend_continuous_integration_backend_continuous_integration_connect.php';

function run_frontend_layer_ci(): array {
    $reports = [
        'frontend_foundation' => (new FrontendFoundationManager())->health(),
        'frontend_infrastructure' => (new FrontendInfrastructureManager())->health(),
        'foundation_connection' => frontend_foundation_backend_foundation_connect(),
        'infrastructure_connection' => (new FrontendInfrastructureBackendInfrastructureConnector())->connect(),
        'root_ci_connection' => frontend_continuous_integration_root_continuous_integration_connect(),
        'backend_ci_connection' => frontend_continuous_integration_backend_continuous_integration_connect(),
    ];
    $checks = [];
    foreach ($reports as $name=>$report) { $checks[$name] = (bool)($report['healthy'] ?? $report['connected'] ?? false); }
    $healthy = !in_array(false,$checks,true);
    return ['name'=>'FRONTEND LAYER PHP CI','status'=>$healthy?'PASS':'FAIL','checks'=>$checks,'reports'=>$reports,'healthy'=>$healthy];
}
if (basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    $report = run_frontend_layer_ci();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
