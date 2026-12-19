<?php
/** Read-only contract check for RAJESHKHANDELWALOFFICIAL; does not grant access. */
$manifestPath = dirname(__DIR__) . '/profile.json';
$data = json_decode(file_get_contents($manifestPath), true, 512, JSON_THROW_ON_ERROR);
$expected = [
    'user_id' => 'USR-D8F77F36D3194FA5',
    'username' => 'RAJESHKHANDELWALOFFICIAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
foreach ($expected as $key => $value) {
    if (($data[$key] ?? null) !== $value) {
        fwrite(STDERR, "Profile contract mismatch: {$key}" . PHP_EOL);
        exit(1);
    }
}
echo "RAJESHKHANDELWALOFFICIAL: profile contract OK (pending verification)" . PHP_EOL;
