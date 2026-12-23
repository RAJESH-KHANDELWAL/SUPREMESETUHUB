<?php
/** CI global connection check: frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem -> backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem. */
$root = dirname(__DIR__, 4);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", 'target' => "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
