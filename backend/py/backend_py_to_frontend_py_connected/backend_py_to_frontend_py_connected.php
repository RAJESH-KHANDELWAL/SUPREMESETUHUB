<?php
/** PY root connection check: backend/py -> frontend/py. */
$root = dirname(__DIR__, 3);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/py");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/py");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "backend/py", 'target' => "frontend/py", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
