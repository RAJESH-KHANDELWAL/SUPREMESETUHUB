<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
require_once $repoRoot . '/backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/manager.php';

function expectGoogleConfig(bool $condition, string $message): void { if (!$condition) throw new RuntimeException($message); }
$manager = new GoogleConfigManager();
$snapshot = $manager->initialize();
expectGoogleConfig(($snapshot['namespace'] ?? null) === 'google', 'Google config namespace mismatch.');
expectGoogleConfig(is_array($snapshot['values'] ?? null), 'Google config values must be an array.');
expectGoogleConfig(($snapshot['valid'] ?? null) === true, 'Default Google config must be valid.');
expectGoogleConfig(in_array('secret_protection', $manager->catalog()['capabilities'] ?? [], true), 'Secret protection capability missing.');
expectGoogleConfig(($manager->diagnostics()['configuration_valid'] ?? null) === true, 'Config diagnostics must report valid defaults.');
echo "GOOGLE CONFIG PHP TESTS: PASS\n";
