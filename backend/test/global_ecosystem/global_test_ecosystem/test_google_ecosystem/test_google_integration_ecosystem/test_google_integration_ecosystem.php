<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('integration', 'backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/manager.php', 'test_google_integration_ecosystem.php');
