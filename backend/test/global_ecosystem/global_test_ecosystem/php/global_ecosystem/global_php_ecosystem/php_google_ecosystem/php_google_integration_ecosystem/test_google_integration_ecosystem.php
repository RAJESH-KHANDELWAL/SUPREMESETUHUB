<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
require_once $repoRoot . '/backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/manager.php';

function expectGoogleIntegration(bool $condition, string $message): void { if (!$condition) throw new RuntimeException($message); }
$service = new GoogleIntegrationEcosystem([]);
$metadata = $service->metadata();
expectGoogleIntegration(($metadata['name'] ?? null) === 'GOOGLE INTEGRATION ECOSYSTEM', 'Integration ecosystem identity mismatch.');
expectGoogleIntegration(in_array('GMAIL', $metadata['capabilities'] ?? [], true), 'Gmail capability missing.');
expectGoogleIntegration(in_array('GOOGLE_DRIVE', $metadata['capabilities'] ?? [], true), 'Drive capability missing.');
expectGoogleIntegration(($metadata['live_connection_verified'] ?? null) === false, 'Integration metadata must not claim live connectivity.');
$readiness = $service->readiness();
expectGoogleIntegration(($readiness['status'] ?? null) === 'NEEDS_CONFIGURATION', 'Empty environment must require configuration.');
expectGoogleIntegration(($readiness['secret_values_exposed'] ?? null) === false, 'Readiness must not expose secrets.');
expectGoogleIntegration(GoogleIntegrationEcosystem::validateConfig(['redirect_uri'=>'http://example.test/callback']) !== [], 'HTTP redirect URI must be rejected.');
echo "GOOGLE INTEGRATION PHP TESTS: PASS\n";
