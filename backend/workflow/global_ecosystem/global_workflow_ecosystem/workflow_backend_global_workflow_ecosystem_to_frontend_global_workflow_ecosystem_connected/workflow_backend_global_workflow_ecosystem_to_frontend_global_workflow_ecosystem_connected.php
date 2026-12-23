<?php
/** WORKFLOW global connection check: backend/workflow/global_ecosystem/global_workflow_ecosystem -> frontend/workflow/global_ecosystem/global_workflow_ecosystem. */
$root = dirname(__DIR__, 4);
$source = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/workflow/global_ecosystem/global_workflow_ecosystem");
$target = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/workflow/global_ecosystem/global_workflow_ecosystem");
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = $path; } }
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => "backend/workflow/global_ecosystem/global_workflow_ecosystem", 'target' => "frontend/workflow/global_ecosystem/global_workflow_ecosystem", 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
