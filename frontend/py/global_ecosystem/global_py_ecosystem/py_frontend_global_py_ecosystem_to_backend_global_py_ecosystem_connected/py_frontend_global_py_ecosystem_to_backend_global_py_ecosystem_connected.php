<?php
/** PY global connection check: frontend/py/global_ecosystem/global_py_ecosystem -> backend/py/global_ecosystem/global_py_ecosystem. */
$root = dirname(__DIR__, 4);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/py/global_ecosystem/global_py_ecosystem");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/py/global_ecosystem/global_py_ecosystem");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "frontend/py/global_ecosystem/global_py_ecosystem", 'target' => "backend/py/global_ecosystem/global_py_ecosystem", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
