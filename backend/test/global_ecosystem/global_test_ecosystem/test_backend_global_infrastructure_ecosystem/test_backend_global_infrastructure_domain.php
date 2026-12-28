<?php
declare(strict_types=1);

$managers = [
    'android' => 'GlobalAndroidEcosystemManager',
    'backup' => 'GlobalBackupEcosystemManager',
    'rebackup' => 'RebackupEcosystemManager',
    'recovery' => 'RecoveryEcosystemManager',
    'rerecovery' => 'RerecoveryEcosystemManager',
    'redatabase' => 'RedatabaseEcosystemManager',
    'history' => 'HistoryEcosystemManager',
    'rehistory' => 'RehistoryEcosystemManager',
    'storage' => 'StorageEcosystemManager',
    'restorage' => 'RestorageEcosystemManager',
    'sync' => 'SyncEcosystemManager',
    'resync' => 'ResyncEcosystemManager',
];
$domain = $argv[1] ?? '';
if (!isset($managers[$domain])) {
    throw new InvalidArgumentException("Unknown infrastructure domain: $domain");
}
$base = dirname(__DIR__, 5) . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/';
require_once $base . "$domain/global_ecosystem/global_{$domain}_ecosystem/manager.php";
$class = $managers[$domain];
$report = (new $class())->health();
if (($report['ecosystem_id'] ?? null) !== "global-$domain-ecosystem"
    || ($report['healthy'] ?? null) !== true
    || ($report['status'] ?? null) !== 'READY'
    || ($report['provider_operations_enabled'] ?? null) !== false) {
    throw new RuntimeException("Infrastructure health check failed: $domain " . json_encode($report));
}
echo "PASS: $domain infrastructure health\n";
