<?php
declare(strict_types=1);

require_once dirname(__DIR__, 4) . '/backend/engine/global_ecosystem/global_engine_ecosystem/catalog.php';

if (!class_exists('GlobalSupremeEcosystemCatalog')) {
    throw new RuntimeException('Engine catalog bridge was not loaded.');
}
if (GlobalSupremeEcosystemCatalog::TARGET_UNIQUE_ENTRIES !== 2468) {
    throw new RuntimeException('Engine catalog target contract changed unexpectedly.');
}
$googleEngineManager = dirname(__DIR__, 4) . '/backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/manager.py';
if (!is_file($googleEngineManager)) {
    throw new RuntimeException('Google Engine Python manager is missing from the expected ecosystem path.');
}
if (!is_callable([GlobalSupremeEcosystemCatalog::class, 'load']) ||
    !is_callable([GlobalSupremeEcosystemCatalog::class, 'summary'])) {
    throw new RuntimeException('Engine catalog public contract is incomplete.');
}
echo "GOOGLE ENGINE PHP TESTS: PASS (PHP catalog bridge contract)\n";
