<?php
/** BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM regression test. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/infrastructure/manager.php';
require_once $root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php';
$manager = new BackendGlobalInfrastructureEcosystemManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['provider_operations_enabled'] ?? true) !== false) { throw new RuntimeException('Provider operations must remain disabled'); }
echo 'BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PHP tests passed.' . PHP_EOL;

$rootHealth = (new BackendInfrastructureManager())->health();
if (!$rootHealth['healthy']) { fwrite(STDERR, json_encode($rootHealth['checks']) . PHP_EOL); exit(1); }
if (!$report['healthy']) { fwrite(STDERR, json_encode($report['checks']) . PHP_EOL); exit(1); }
