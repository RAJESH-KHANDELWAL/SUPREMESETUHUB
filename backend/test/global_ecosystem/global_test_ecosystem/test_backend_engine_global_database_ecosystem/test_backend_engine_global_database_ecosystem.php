<?php
declare(strict_types=1);

// Exercise the structural contract without opening a provider connection.
require_once dirname(__DIR__, 4) . '/engine/global_ecosystem/global_engine_ecosystem/database/global_ecosystem/global_database_ecosystem/manager.php';

$health = (new DatabaseEngineEcosystemManager())->health();
$expected = [
    'status' => 'STRUCTURALLY_HEALTHY',
    'healthy' => true,
    'provider_connections_verified' => false,
    'database_persistence_verified' => false,
];
foreach ($expected as $key => $value) {
    if (($health[$key] ?? null) !== $value) {
        fwrite(STDERR, "Unexpected database engine health field: {$key}\n");
        exit(1);
    }
}
foreach (['canonical_database_engine', 'canonical_database_service'] as $check) {
    if (($health['checks'][$check] ?? null) !== true) {
        fwrite(STDERR, "Missing database dependency: {$check}\n");
        exit(1);
    }
}
