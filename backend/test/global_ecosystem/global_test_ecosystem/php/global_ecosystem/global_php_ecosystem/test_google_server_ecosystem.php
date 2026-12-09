<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
$manager = $repoRoot . '/backend/global_ecosystem/google_ecosystem/google_server_ecosystem/manager.php';
if (!is_file($manager)) { fwrite(STDERR, "Google SERVER manager.php is missing\n"); exit(1); }
ob_start();
require $manager;
$output = ob_get_clean();
$result = json_decode($output === false ? '' : $output, true);
if (!is_array($result)) { fwrite(STDERR, "Google SERVER manager returned invalid JSON\n"); exit(1); }
if (($result['layer'] ?? null) !== 'SERVER' || ($result['status'] ?? null) !== 'metadata_index_ready') {
    fwrite(STDERR, "Google SERVER manager contract mismatch\n"); exit(1);
}
if (($result['live_google_connection_verified'] ?? true) !== false) {
    fwrite(STDERR, "Google SERVER must not claim live connectivity\n"); exit(1);
}
foreach (($result['required_files'] ?? []) as $present) {
    if ($present !== true) { fwrite(STDERR, "Google SERVER required package file is missing\n"); exit(1); }
}
echo "GOOGLE SERVER PHP REGRESSION: PASS\n";
