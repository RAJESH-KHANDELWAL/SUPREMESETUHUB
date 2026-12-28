<?php
declare(strict_types=1);

$root = __DIR__;
while (!is_file($root . '/backend/foundation/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/foundation/manager.php';

$manager = new BackendFoundationManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND FOUNDATION') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['healthy'] ?? false) !== true) { throw new RuntimeException('Foundation health check failed'); }
foreach (['backend_to_frontend', 'frontend_to_backend'] as $direction) {
    $folder = basename($report['contract']['connections'][$direction] ?? '');
    foreach (['folder', 'python', 'php'] as $part) {
        if (($report['checks'][$folder . '_' . $part] ?? false) !== true) {
            throw new RuntimeException("Missing Foundation connection: $direction ($part)");
        }
    }
}
foreach (['backend/foundation', 'frontend/infrastructure'] as $package) {
    foreach (['__init__.py', 'manager.py', 'manager.php'] as $file) {
        if (!is_file("$root/$package/$file")) {
            throw new RuntimeException("Missing cross-layer dependency: $package/$file");
        }
    }
}
echo 'BACKEND FOUNDATION PHP tests passed.' . PHP_EOL;
