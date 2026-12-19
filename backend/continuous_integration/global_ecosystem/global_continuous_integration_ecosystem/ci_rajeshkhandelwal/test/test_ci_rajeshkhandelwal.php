<?php
/** Read-only contract check for RAJESHKHANDELWAL; does not grant access. */
$manifestPath = dirname(__DIR__) . '/profile.json';
$data = json_decode(file_get_contents($manifestPath), true, 512, JSON_THROW_ON_ERROR);
$expected = [
    'user_id' => 'USR-B7E009D3DA7E9D2A',
    'username' => 'RAJESHKHANDELWAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
foreach ($expected as $key => $value) {
    if (($data[$key] ?? null) !== $value) {
        fwrite(STDERR, "Profile contract mismatch: {$key}" . PHP_EOL);
        exit(1);
    }
}
echo "RAJESHKHANDELWAL: profile contract OK (pending verification)" . PHP_EOL;
