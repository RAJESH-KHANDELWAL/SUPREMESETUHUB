<?php
/** Executable PHP smoke test for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM. */
declare(strict_types=1);

$root = dirname(__DIR__);
$categories = [];
foreach (new DirectoryIterator($root) as $entry) {
    if ($entry->isDot() || !$entry->isDir() || in_array($entry->getFilename(), ['test', 'data'], true)) {
        continue;
    }
    $dir = $entry->getPathname();
    if (is_file($dir . '/manager.py') && is_file($dir . '/manager.php')
        && is_file($dir . '/__init__.py') && is_file($dir . '/README.md')) {
        $categories[] = $dir;
    }
}
if (count($categories) !== 36) {
    fwrite(STDERR, 'Expected 36 CORE category packages; found ' . count($categories) . PHP_EOL);
    exit(1);
}
require_once $root . '/global_entity_relationships_core_ecosystem/manager.php';
$status = GlobalEntityRelationshipsCoreManager::status();
if (($status['live_connection_verified'] ?? null) !== false
    || ($status['persistence_enabled'] ?? null) !== false) {
    fwrite(STDERR, 'CORE manager must remain metadata-only.' . PHP_EOL);
    exit(1);
}
echo "CORE ecosystem PHP smoke test passed (36 categories)." . PHP_EOL;
