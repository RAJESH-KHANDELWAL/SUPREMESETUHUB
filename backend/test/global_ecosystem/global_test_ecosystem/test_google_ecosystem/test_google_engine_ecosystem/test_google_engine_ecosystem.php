<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('engine', 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/manager.php', 'test_google_engine_ecosystem.php');
