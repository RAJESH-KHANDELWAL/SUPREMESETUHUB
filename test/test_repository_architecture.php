<?php
$root = dirname(__DIR__);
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
$ok = true;
foreach ($reports as $report) { $ok = $ok && (bool)($report['healthy'] ?? $report['connected'] ?? false); }
echo $ok ? "Three-layer repository PHP checks: PASS\n" : "Three-layer repository PHP checks: FAIL\n";
exit($ok ? 0 : 1);
