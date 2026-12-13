<?php
declare(strict_types=1);
require_once __DIR__ . '/manager.php';
$status = google_provider_engine_official_data_status();
if (($status['provider'] ?? null) !== 'Google' || ($status['repository_layer'] ?? null) !== 'ENGINE') throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_CONTRACT_FAILED');
if (($status['official_source_count'] ?? 0) !== 9 || ($status['official_engine_service_count'] ?? 0) !== 8 || ($status['repository_or_ci_data_included'] ?? true) !== false) throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_OFFICIAL_DATA_BOUNDARY_FAILED');
echo "GOOGLE PROVIDER ENGINE OFFICIAL DATA PHP CONTRACT: PASS\n";
