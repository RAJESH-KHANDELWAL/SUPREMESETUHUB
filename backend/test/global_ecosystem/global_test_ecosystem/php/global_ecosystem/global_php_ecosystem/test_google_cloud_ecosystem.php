<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
$manager = $repoRoot . '/backend/global_ecosystem/google_ecosystem/google_cloud_ecosystem/manager.php';
if (!is_file($manager)) { fwrite(STDERR, "Google CLOUD manager.php is missing\n"); exit(1); }
ob_start();
require $manager;
$output = ob_get_clean();
$result = json_decode($output === false ? '' : $output, true);
if (!is_array($result)) { fwrite(STDERR, "Google CLOUD manager returned invalid JSON\n"); exit(1); }
if (($result['role'] ?? null) !== 'CROSS_LAYER_INDEX' || ($result['status'] ?? null) !== 'metadata_index_ready') {
    fwrite(STDERR, "Google CLOUD manager contract mismatch\n"); exit(1);
}
if (($result['all_layer_paths_present'] ?? false) !== true) {
    fwrite(STDERR, "Google CLOUD cross-layer paths are incomplete\n"); exit(1);
}
if (($result['live_connection_verified'] ?? true) !== false || ($result['resources_provisioned'] ?? true) !== false) {
    fwrite(STDERR, "Google CLOUD manager must remain read-only\n"); exit(1);
}
echo "GOOGLE CLOUD PHP REGRESSION: PASS\n";
