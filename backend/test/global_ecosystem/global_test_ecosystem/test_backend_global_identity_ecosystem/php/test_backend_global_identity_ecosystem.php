<?php
declare(strict_types=1);

/** Structural checks for Backend Global Identity source, tests, and CI runners. */
$root = dirname(__DIR__, 6);
$required = [
    $root . '/backend/identity/generator.py',
    $root . '/backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py',
    $root . '/backend/identity/global_ecosystem/global_identity_ecosystem/service.py',
    $root . '/backend/identity/global_ecosystem/global_user_identity_ecosystem/service.py',
    $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_identity_ecosystem/py/test_backend_global_identity_ecosystem.py',
    $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/ci_backend_global_identity_ecosystem.py',
    $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/ci_backend_global_identity_ecosystem.php',
];

$missing = array_values(array_filter($required, static fn(string $path): bool => !is_file($path)));
if ($missing !== []) {
    fwrite(STDERR, "Global Identity test prerequisites missing:\n" . implode("\n", $missing) . "\n");
    exit(1);
}

echo "BACKEND GLOBAL IDENTITY PHP STRUCTURE TEST: PASS\n";
exit(0);
