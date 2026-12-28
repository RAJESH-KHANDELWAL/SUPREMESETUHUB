<?php
declare(strict_types=1);

$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/foundation/manager.php';
require_once $root . '/backend/foundation/backend_foundation_frontend_infrastructure_connect.php';
$manager = new BackendFoundationManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND FOUNDATION') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['healthy'] ?? false) !== true) { throw new RuntimeException('Foundation health check failed'); }
if (backend_foundation_frontend_infrastructure()['connected'] !== true) { throw new RuntimeException('Backend Foundation connector check failed'); }
echo 'BACKEND FOUNDATION PHP tests passed.' . PHP_EOL;
