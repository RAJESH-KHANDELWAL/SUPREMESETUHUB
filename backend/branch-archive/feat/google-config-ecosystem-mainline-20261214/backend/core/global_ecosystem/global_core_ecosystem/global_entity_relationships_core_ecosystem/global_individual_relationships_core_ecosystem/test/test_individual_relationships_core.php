<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';
$status = IndividualRelationshipsCoreManager::status();
if (($status['success'] ?? false) !== true || ($status['persistence_enabled'] ?? true) !== false) { exit(1); }
echo 'Individual Relationships CORE smoke test passed.' . PHP_EOL;
