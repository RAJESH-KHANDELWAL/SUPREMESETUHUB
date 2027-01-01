<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('server', 'backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/manager.php', 'test_google_server_ecosystem.php');
