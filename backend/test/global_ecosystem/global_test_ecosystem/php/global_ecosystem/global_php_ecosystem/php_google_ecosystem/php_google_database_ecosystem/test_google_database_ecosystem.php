<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
$managerPath = $repoRoot . '/backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/manager.php';
ob_start();
require $managerPath;
$output = ob_get_clean();
$status = json_decode((string) $output, true, 512, JSON_THROW_ON_ERROR);

if (($status['provider'] ?? null) !== 'Google' || ($status['layer'] ?? null) !== 'DATABASE') {
    throw new RuntimeException('Google database manager identity is invalid.');
}
if (($status['manager_pair_present'] ?? false) !== true) {
    throw new RuntimeException('Python/PHP Google database manager pair is incomplete.');
}
if (($status['live_connection_verified'] ?? true) !== false) {
    throw new RuntimeException('Database manager must not claim a live connection.');
}
if (($status['official_data_directory_present'] ?? false) !== true) {
    throw new RuntimeException('Google official data directory is missing.');
}
echo "GOOGLE DATABASE PHP TESTS: PASS\n";
