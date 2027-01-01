<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 1).'/test_google_ecosystem.php';
$check('dns', 'backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/manager.php', 'test_google_dns_ecosystem.php');
