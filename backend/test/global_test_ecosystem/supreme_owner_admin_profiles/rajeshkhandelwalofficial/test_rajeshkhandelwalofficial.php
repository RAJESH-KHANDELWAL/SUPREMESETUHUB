<?php
$profile = require dirname(__DIR__, 5) . '/php/global_ecosystem/global_php_ecosystem/supreme_owner_admin_profiles/rajeshkhandelwalofficial/rajeshkhandelwalofficial.php';
$expected = [
    'user_id' => 'USR-D8F77F36D3194FA5',
    'username' => 'RAJESHKHANDELWALOFFICIAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
if ($profile !== $expected) {
    fwrite(STDERR, "Profile contract mismatch for RAJESHKHANDELWALOFFICIAL" . PHP_EOL);
    exit(1);
}
echo "RAJESHKHANDELWALOFFICIAL: profile contract OK" . PHP_EOL;
