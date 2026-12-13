<?php
declare(strict_types=1);
require_once __DIR__ . '/manager.php';
require_once dirname(__DIR__) . '/google_official_data/manager.php';
$status = google_provider_storage_official_data_status();
if (($status['provider'] ?? null) !== 'Google' || ($status['repository_layer'] ?? null) !== 'STORAGE'
    || ($status['official_source_count'] ?? 0) !== 4
    || ($status['repository_or_ci_data_included'] ?? true) !== false
    || ($status['storage_operations_enabled'] ?? true) !== false) {
    throw new RuntimeException('GOOGLE_PROVIDER_STORAGE_OFFICIAL_DATA_CONTRACT_FAILED');
}
$view = google_storage___official_data_status();
if (($view['domain'] ?? null) !== 'storage' || ($view['official_source_count'] ?? 0) !== 4
    || ($view['repository_or_ci_data_included'] ?? true) !== false) {
    throw new RuntimeException('GOOGLE_STORAGE_OFFICIAL_DATA_VIEW_CONTRACT_FAILED');
}
echo "GOOGLE PROVIDER STORAGE OFFICIAL DATA PHP CONTRACT: PASS\n";
