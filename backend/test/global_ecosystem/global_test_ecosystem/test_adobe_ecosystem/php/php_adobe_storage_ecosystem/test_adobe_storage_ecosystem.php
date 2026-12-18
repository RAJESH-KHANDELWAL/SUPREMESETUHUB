<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7) . '/backend/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem';
require_once $root . '/php/AdobeStorageCatalog.php';
$metadata = AdobeStorageCatalog::describe();
if (($metadata['ecosystem_id'] ?? null) !== 'ADOBE_STORAGE_ECOSYSTEM') throw new RuntimeException('Storage identity mismatch.');
if (($metadata['category_count'] ?? null) !== 9) throw new RuntimeException('Storage category count mismatch.');
if (($metadata['external_connection_state'] ?? null) !== 'NOT_CONFIGURED') throw new RuntimeException('Storage connection status mismatch.');
if (($metadata['storage_operations_enabled'] ?? true) !== false) throw new RuntimeException('Storage operations must remain disabled.');
echo "ADOBE STORAGE PHP TESTS: PASS\n";
