<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('model', 'backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/manager.php', 'test_google_model_ecosystem.php');
