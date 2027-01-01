<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('api', 'backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/manager.php', 'test_google_api_ecosystem.php');
