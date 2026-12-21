<?php
declare(strict_types=1);
$root = dirname(__DIR__, 4);
$required = [
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/service_contracts.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/service_contracts.php',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/test/py/test_service_contracts.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/test/php/test_service_contracts.php',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/README.md',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/catalog.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/contracts.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/manager.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/manager.php',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/test/py/test_contract.py',
    'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/test/php/test_manager.php',
    'hotspot/global_ecosystem/global_hotspot_ecosystem/README.md',
    'continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/README.md',
    'continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.py',
    'continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.php',
    'workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml',
    'test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py',
    'test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php',
    '.github/workflows/workflow_backend_global_hotspot_ecosystem.yml'
];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($root . '/' . $p)));
if ($missing !== []) { fwrite(STDERR, "Missing Backend Global Hotspot files:\\n" . implode("\\n", $missing) . "\\n"); exit(1); }
echo "Backend Global Hotspot structural check: PASS\\n";
