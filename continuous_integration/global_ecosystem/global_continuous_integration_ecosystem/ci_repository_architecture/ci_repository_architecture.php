<?php
/** Three-layer PHP structural CI entry point. */
$root = dirname(__DIR__, 4);
require_once $root.'/foundation/manager.php';
require_once $root.'/infrastructure/manager.php';
require_once $root.'/backend/foundation/manager.php';
require_once $root.'/backend/infrastructure/manager.php';
require_once $root.'/frontend/foundation/manager.php';
require_once $root.'/frontend/infrastructure/manager.php';
require_once $root.'/backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.php';
require_once $root.'/frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.php';
$reports = [
    (new RepositoryFoundationManager())->health(),
    (new RepositoryInfrastructureManager())->health(),
    (new BackendFoundationManager())->health(),
    (new BackendInfrastructureManager())->health(),
    (new FrontendFoundationManager())->health(),
    (new FrontendInfrastructureManager())->health(),
    (new BackendInfrastructureFrontendInfrastructureConnector())->connect(),
    (new FrontendInfrastructureBackendInfrastructureConnector())->connect()
];
$healthy = true;
foreach ($reports as $report) {
    $healthy = $healthy && (bool)($report['healthy'] ?? $report['connected'] ?? false);
}
echo json_encode(['name'=>'THREE-LAYER PHP ARCHITECTURE CI','status'=>$healthy?'PASS':'FAIL','reports'=>$reports,'healthy'=>$healthy], JSON_PRETTY_PRINT).PHP_EOL;
exit($healthy ? 0 : 1);
