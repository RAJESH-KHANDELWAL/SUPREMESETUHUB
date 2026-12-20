<?php
declare(strict_types=1);

/**
 * Structural checks for the backend Identity CI ecosystem.
 * Runtime business assertions are maintained in the Python pytest suite.
 */
$root = dirname(__DIR__, 6);
$required = [
    $root . '/backend/identity/generator.py',
    $root . '/backend/identity/service.py',
    $root . '/backend/identity/validator.py',
    $root . '/backend/test/test_identity.py',
    $root . '/backend/test/test_identity_gate.py',
    $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_identity_ecosystem/ci_backend_identity_ecosystem.py',
    $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/ci_backend_global_identity_ecosystem.py',
];

$missing = array_values(array_filter($required, static fn(string $path): bool => !is_file($path)));
if ($missing !== []) {
    fwrite(STDERR, "Identity test prerequisites missing:\n" . implode("\n", $missing) . "\n");
    exit(1);
}

echo "BACKEND IDENTITY PHP STRUCTURE TEST: PASS\n";
exit(0);
