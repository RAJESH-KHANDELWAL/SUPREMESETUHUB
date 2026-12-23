<?php
/** PHP global connection check: backend/php/global_ecosystem/global_php_ecosystem -> frontend/php/global_ecosystem/global_php_ecosystem. */
$root = dirname(__DIR__, 4);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/php/global_ecosystem/global_php_ecosystem");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/php/global_ecosystem/global_php_ecosystem");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "backend/php/global_ecosystem/global_php_ecosystem", 'target' => "frontend/php/global_ecosystem/global_php_ecosystem", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
