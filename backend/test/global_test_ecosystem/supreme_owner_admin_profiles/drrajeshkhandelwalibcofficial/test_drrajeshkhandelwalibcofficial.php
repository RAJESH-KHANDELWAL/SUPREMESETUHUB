<?php
$profile = require dirname(__DIR__, 5) . '/php/global_ecosystem/global_php_ecosystem/supreme_owner_admin_profiles/drrajeshkhandelwalibcofficial/drrajeshkhandelwalibcofficial.php';
$expected = [
    'user_id' => 'USR-3859A1C466C19F8F',
    'username' => 'DRRAJESHKHANDELWALIBCOFFICIAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
if ($profile !== $expected) {
    fwrite(STDERR, "Profile contract mismatch for DRRAJESHKHANDELWALIBCOFFICIAL" . PHP_EOL);
    exit(1);
}
echo "DRRAJESHKHANDELWALIBCOFFICIAL: profile contract OK" . PHP_EOL;
