<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('cloud', 'backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/manager.php', 'test_google_cloud_ecosystem.php');
