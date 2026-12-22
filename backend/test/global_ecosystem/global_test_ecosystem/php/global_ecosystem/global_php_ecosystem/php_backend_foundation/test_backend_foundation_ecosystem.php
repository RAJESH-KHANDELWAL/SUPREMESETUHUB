<?php
/** BACKEND FOUNDATION ECOSYSTEM regression test. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/foundation/manager.php';
$manager = new BackendFoundationManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND FOUNDATION ECOSYSTEM') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['healthy'] ?? false) !== true) { throw new RuntimeException('Foundation health check failed'); }
echo 'BACKEND FOUNDATION ECOSYSTEM PHP tests passed.' . PHP_EOL;
