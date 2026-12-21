<?php
declare(strict_types=1);
$root = dirname(__DIR__, 4);
$required = [
'backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/README.md',
'backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/manager.py',
'workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml',
'backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml',
'test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py',
'test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php',
'backend/test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py',
'backend/test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php'];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($root . '/' . $p)));
if ($missing !== []) { fwrite(STDERR, "Missing Hotspot files:\n" . implode("\n", $missing) . "\n"); exit(1); }
echo "Repository Backend Global Hotspot CI: PASS\n";
