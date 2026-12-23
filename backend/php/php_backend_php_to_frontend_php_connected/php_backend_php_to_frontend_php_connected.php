<?php
/** PHP root connection check: backend/php -> frontend/php. */
$root = dirname(__DIR__, 3);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/php");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/php");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "backend/php", 'target' => "frontend/php", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
