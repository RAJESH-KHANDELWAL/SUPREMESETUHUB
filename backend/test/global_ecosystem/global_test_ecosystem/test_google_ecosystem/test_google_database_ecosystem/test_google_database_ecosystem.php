<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('database', 'backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/manager.php', 'test_google_database_ecosystem.php');
