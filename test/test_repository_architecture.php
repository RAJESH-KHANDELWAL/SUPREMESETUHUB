<?php
require_once dirname(__DIR__).'/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture/ci_repository_architecture.php';
$report = run_repository_architecture_ci();
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($report['healthy'] ? 0 : 1);
