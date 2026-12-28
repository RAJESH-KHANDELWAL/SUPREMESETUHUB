<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
require_once $repoRoot . '/backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/manager.php';

function expectGoogleMonitoring(bool $condition, string $message): void { if (!$condition) throw new RuntimeException($message); }
$monitoring = new GoogleMonitoringEcosystem(['GOOGLE_CLOUD_PROJECT'=>'','GOOGLE_APPLICATION_CREDENTIALS'=>'']);
$metadata = $monitoring->metadata();
expectGoogleMonitoring(($metadata['provider'] ?? null) === 'GOOGLE_CLOUD', 'Monitoring provider must be Google Cloud.');
expectGoogleMonitoring(in_array('CLOUD_MONITORING_METRICS', $metadata['capabilities'] ?? [], true), 'Monitoring metrics capability missing.');
expectGoogleMonitoring(($metadata['telemetry_collection_enabled'] ?? null) === false, 'Telemetry must remain disabled by default.');
$readiness = $monitoring->readiness();
expectGoogleMonitoring(($readiness['status'] ?? null) === 'NEEDS_CONFIGURATION', 'Empty environment must require configuration.');
expectGoogleMonitoring(($readiness['secret_values_exposed'] ?? null) === false, 'Readiness must not expose secret values.');
expectGoogleMonitoring(($readiness['live_connection_verified'] ?? null) === false, 'Monitoring must not claim a live connection.');
echo "GOOGLE MONITORING PHP TESTS: PASS\n";
