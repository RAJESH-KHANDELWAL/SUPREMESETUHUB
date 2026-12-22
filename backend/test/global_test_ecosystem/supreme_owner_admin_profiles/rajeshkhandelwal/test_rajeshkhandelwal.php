<?php
$profile = require dirname(__DIR__, 5) . '/php/global_ecosystem/global_php_ecosystem/supreme_owner_admin_profiles/rajeshkhandelwal/rajeshkhandelwal.php';
$expected = [
    'user_id' => 'USR-B7E009D3DA7E9D2A',
    'username' => 'RAJESHKHANDELWAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
if ($profile !== $expected) {
    fwrite(STDERR, "Profile contract mismatch for RAJESHKHANDELWAL" . PHP_EOL);
    exit(1);
}
echo "RAJESHKHANDELWAL: profile contract OK" . PHP_EOL;
