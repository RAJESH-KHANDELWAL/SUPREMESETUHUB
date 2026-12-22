<?php
/** BACKEND INFRASTRUCTURE ECOSYSTEM regression test. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/infrastructure/manager.php';
$manager = new BackendInfrastructureManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND INFRASTRUCTURE ECOSYSTEM') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['provider_operations_enabled'] ?? true) !== false) { throw new RuntimeException('Provider operations must remain disabled'); }
echo 'BACKEND INFRASTRUCTURE ECOSYSTEM PHP tests passed.' . PHP_EOL;
