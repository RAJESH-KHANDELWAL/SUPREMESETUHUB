<?php
$backend = dirname(__DIR__, 4);
$profile = require $backend . '/php/global_ecosystem/global_php_ecosystem/supreme_owner_admin_profiles/drrajeshkhandelwalibc/drrajeshkhandelwalibc.php';
$expected = ['user_id' => 'USR-7AD11C3BDCCDB5F9', 'username' => 'DRRAJESHKHANDELWALIBC', 'role_id' => 'SUPREME_OWNER_ADMIN', 'status' => 'PENDING_ACCOUNT_VERIFICATION'];
if ($profile !== $expected) { fwrite(STDERR, 'Profile contract mismatch' . PHP_EOL); exit(1); }
echo 'DRRAJESHKHANDELWALIBC: profile contract OK' . PHP_EOL;
