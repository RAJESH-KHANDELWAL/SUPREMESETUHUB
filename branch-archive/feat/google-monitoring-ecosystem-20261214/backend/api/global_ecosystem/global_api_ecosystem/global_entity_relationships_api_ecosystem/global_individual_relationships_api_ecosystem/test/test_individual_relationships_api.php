<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/manager.php';
$status = IndividualRelationshipsAPIManager::status();
if (($status['success'] ?? false) !== true || ($status['write_api_enabled'] ?? true) !== false) { exit(1); }
echo 'Individual Relationships API smoke test passed.' . PHP_EOL;
