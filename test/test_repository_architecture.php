<?php
require_once dirname(__DIR__).'/continuous_integration/ci_repository_layers.php';
$report = run_repository_layer_ci();
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($report['healthy'] ? 0 : 1);
