<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('storage', 'backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.php', 'test_google_storage_ecosystem.php');
