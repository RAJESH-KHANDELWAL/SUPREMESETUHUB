<?php
declare(strict_types=1);
$root = dirname(__DIR__, 5);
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
    'backend/hotspot/global_ecosystem/global_hotspot_ecosystem/README.md',
    'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/README.md',
    'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.py',
    'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.php',
    'backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml',
    'backend/test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py',
    'backend/test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php',
    'backend/.github/workflows/workflow_backend_global_hotspot_ecosystem.yml'
];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($root . '/' . $p)));
if ($missing !== []) { fwrite(STDERR, "Missing Backend Global Hotspot files:\\n" . implode("\\n", $missing) . "\\n"); exit(1); }
echo "Backend Global Hotspot structural check: PASS\\n";
