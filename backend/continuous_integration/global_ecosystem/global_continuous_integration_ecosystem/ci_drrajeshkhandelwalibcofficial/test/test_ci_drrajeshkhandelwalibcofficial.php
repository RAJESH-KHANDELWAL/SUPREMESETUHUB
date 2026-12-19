<?php
/** Read-only contract check for DRRAJESHKHANDELWALIBCOFFICIAL; does not grant access. */
$manifestPath = dirname(__DIR__) . '/profile.json';
$data = json_decode(file_get_contents($manifestPath), true, 512, JSON_THROW_ON_ERROR);
$expected = [
    'user_id' => 'USR-3859A1C466C19F8F',
    'username' => 'DRRAJESHKHANDELWALIBCOFFICIAL',
    'role_id' => 'SUPREME_OWNER_ADMIN',
    'status' => 'PENDING_ACCOUNT_VERIFICATION',
];
foreach ($expected as $key => $value) {
    if (($data[$key] ?? null) !== $value) {
        fwrite(STDERR, "Profile contract mismatch: {$key}" . PHP_EOL);
        exit(1);
    }
}
echo "DRRAJESHKHANDELWALIBCOFFICIAL: profile contract OK (pending verification)" . PHP_EOL;
