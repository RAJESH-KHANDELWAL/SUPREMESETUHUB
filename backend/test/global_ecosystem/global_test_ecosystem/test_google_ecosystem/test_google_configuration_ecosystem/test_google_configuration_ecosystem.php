<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('configuration', 'backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/manager.php', 'test_google_config_ecosystem.php');
