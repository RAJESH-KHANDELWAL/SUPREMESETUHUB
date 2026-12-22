<?php
declare(strict_types=1);

/** Structural test entry in the Global PHP Ecosystem for Backend Global Identity. */
$root = __DIR__;
while (!is_file($root . '/backend/identity/generator.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
if (!is_file($root . '/backend/identity/generator.py')) {
    fwrite(STDERR, "Repository root could not be located.\\n");
    exit(1);
}

$required = [
    $root . '/backend/identity/generator.py',
    $root . '/backend/identity/global_ecosystem/global_identity_ecosystem/service.py',
    $root . '/backend/identity/global_ecosystem/global_user_identity_ecosystem/service.py',
    $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_identity_ecosystem/py/test_backend_global_identity_ecosystem.py',
    $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/ci_backend_global_identity_ecosystem.py',
];
$missing = array_values(array_filter($required, static fn(string $path): bool => !is_file($path)));
if ($missing !== []) {
    fwrite(STDERR, "Backend Global Identity PHP structural test prerequisites missing:\\n" . implode("\\n", $missing) . "\\n");
    exit(1);
}
echo "BACKEND GLOBAL IDENTITY PHP STRUCTURE TEST: PASS\\n";
