<?php
declare(strict_types=1);
$root=dirname(__DIR__,5);
$test=$root.'/backend/test/global_ecosystem/global_test_ecosystem/test_global_dashboard_user_interface_ecosystem/php/test_global_dashboard_user_interface_ecosystem.php';
if(!is_file($test)){fwrite(STDERR,"Required UI PHP test is missing: {$test}\n");exit(2);}
passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($test),$status); exit($status);
