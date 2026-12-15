<?php
require_once __DIR__ . '/manager.php';
$result = google_provider_validate();
if (($result['provider'] ?? null) !== 'Google' ||
    ($result['status'] ?? null) !== 'official_source_catalog_valid' ||
    ($result['record_count'] ?? null) !== 6 ||
    ($result['completeness'] ?? null) !== 'partial' ||
    ($result['live_google_connection_verified'] ?? true) !== false) {
    fwrite(STDERR, "GOOGLE_PROVIDER_CORE_TEST_FAILED\n");
    exit(1);
}
echo "GOOGLE_PROVIDER_CORE_TESTS_PASSED\n";
