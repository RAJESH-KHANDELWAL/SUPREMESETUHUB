<?php
declare(strict_types=1);

/** Structural checks for the canonical User Identification implementation. */
$root = __DIR__;
while (!is_file($root . '/backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
$service = $root . '/backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py';
$generator = $root . '/backend/identity/generator.py';
$globalService = $root . '/backend/user/global_ecosystem/global_user_ecosystem/service.py';
foreach ([$service, $generator, $globalService] as $file) {
    if (!is_file($file)) {
        fwrite(STDERR, "Required User Identification source is missing: {$file}\n");
        exit(1);
    }
}
$serviceText = file_get_contents($service);
$generatorText = file_get_contents($generator);
$globalText = file_get_contents($globalService);
$checks = [
    'canonical USR format validation' => str_contains($serviceText, 'USR-[0-9A-F]{16}'),
    'single canonical ID generator' => str_contains($serviceText, 'IdentityGenerator.generate_user_id()'),
    '16-character hexadecimal generator' => str_contains($generatorText, 'secrets.token_hex(8).upper()'),
    'global user service delegates to canonical service' => str_contains($globalText, 'from backend.authentication import UserService'),
];
$failed = false;
foreach ($checks as $label => $passed) {
    echo ($passed ? 'PASS: ' : 'FAIL: ') . $label . PHP_EOL;
    $failed = $failed || !$passed;
}
exit($failed ? 1 : 0);
