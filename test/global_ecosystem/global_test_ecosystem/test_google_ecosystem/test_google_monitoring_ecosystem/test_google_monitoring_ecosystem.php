<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('monitoring', 'backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/manager.php', 'test_google_monitoring_ecosystem.php');
