<?php
/** BACKEND GLOBAL FOUNDATION ECOSYSTEM regression test. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
$manager = new BackendGlobalFoundationEcosystemManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND GLOBAL FOUNDATION ECOSYSTEM') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['expected_domain_count'] ?? 0) !== 14 || ($report['present_domain_count'] ?? 0) !== 14) { throw new RuntimeException('Foundation domain structure incomplete'); }
echo 'BACKEND GLOBAL FOUNDATION ECOSYSTEM PHP tests passed.' . PHP_EOL;
