<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('provider', 'backend/global_ecosystem/google_ecosystem/manager.php', 'test_google_provider_ecosystem.php');
