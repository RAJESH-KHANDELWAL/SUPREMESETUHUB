<?php
/** CI root connection check: frontend/continuous_integration -> backend/continuous_integration. */
$root = dirname(__DIR__, 2);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/continuous_integration");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/continuous_integration");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "frontend/continuous_integration", 'target' => "backend/continuous_integration", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
