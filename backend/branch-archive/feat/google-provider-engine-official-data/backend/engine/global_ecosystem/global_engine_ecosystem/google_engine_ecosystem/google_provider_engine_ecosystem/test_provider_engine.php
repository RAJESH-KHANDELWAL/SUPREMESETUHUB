<?php
declare(strict_types=1);
require_once __DIR__ . '/manager.php';
$status = google_provider_engine_official_data_status();
if (($status['provider'] ?? null) !== 'Google') throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_CONTRACT_FAILED');
if (($status['official_source_count'] ?? 0) !== 9 || ($status['official_engine_service_count'] ?? 0) !== 8) throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_OFFICIAL_DATA_BOUNDARY_FAILED');
foreach (['repository_layer', 'repository_or_ci_data_included', 'network_access_performed', 'live_engine_connection_verified', 'read_only', 'official_google_taxonomy'] as $field) {
    if (array_key_exists($field, $status)) throw new RuntimeException('NON_PROVIDER_METADATA_EXPOSED:' . $field);
}
echo "GOOGLE PROVIDER ENGINE OFFICIAL DATA PHP CONTRACT: PASS\n";
