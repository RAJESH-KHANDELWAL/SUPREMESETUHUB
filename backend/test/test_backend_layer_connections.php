<?php
$root = dirname(__DIR__, 2);
require_once $root.'/backend/foundation/manager.php';
require_once $root.'/backend/infrastructure/manager.php';
$checks = [(new BackendFoundationManager())->health(), (new BackendInfrastructureManager())->health()];
$ok = $checks[0]['healthy'] && $checks[1]['healthy'];
echo $ok ? "Backend foundation/infrastructure PHP checks: PASS\n" : "Backend foundation/infrastructure PHP checks: FAIL\n";
exit($ok ? 0 : 1);
