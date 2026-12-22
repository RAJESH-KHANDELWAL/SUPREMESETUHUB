<?php
$root = dirname(__DIR__);
require_once $root.'/foundation/manager.php';
require_once $root.'/infrastructure/manager.php';
$checks = [(new FrontendFoundationManager())->health(), (new FrontendInfrastructureManager())->health()];
$ok = $checks[0]['healthy'] && $checks[1]['healthy'];
echo $ok ? "Frontend foundation/infrastructure PHP checks: PASS\n" : "Frontend foundation/infrastructure PHP checks: FAIL\n";
exit($ok ? 0 : 1);
