<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('core', 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.php', 'test_google_core_ecosystem.php');
