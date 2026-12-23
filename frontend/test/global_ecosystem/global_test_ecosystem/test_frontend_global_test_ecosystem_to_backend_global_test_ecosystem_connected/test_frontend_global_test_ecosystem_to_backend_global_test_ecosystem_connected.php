<?php
/** TEST global connection check: frontend/test/global_ecosystem/global_test_ecosystem -> backend/test/global_ecosystem/global_test_ecosystem. */
$root = dirname(__DIR__, 5);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/test/global_ecosystem/global_test_ecosystem");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/test/global_ecosystem/global_test_ecosystem");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "frontend/test/global_ecosystem/global_test_ecosystem", 'target' => "backend/test/global_ecosystem/global_test_ecosystem", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
