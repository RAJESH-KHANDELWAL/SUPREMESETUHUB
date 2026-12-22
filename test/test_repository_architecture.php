<?php
require_once dirname(__DIR__).'/foundation/manager.php';
require_once dirname(__DIR__).'/infrastructure/manager.php';
$checks = [(new RepositoryFoundationManager())->health(), (new RepositoryInfrastructureManager())->health()];
$ok = $checks[0]['healthy'] && $checks[1]['healthy'];
echo $ok ? "Repository architecture PHP checks: PASS\n" : "Repository architecture PHP checks: FAIL\n";
exit($ok ? 0 : 1);
