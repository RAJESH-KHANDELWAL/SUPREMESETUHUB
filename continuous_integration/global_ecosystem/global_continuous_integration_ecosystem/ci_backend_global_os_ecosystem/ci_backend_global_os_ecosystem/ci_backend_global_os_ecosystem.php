<?php
declare(strict_types=1);
$root=__DIR__; while($root!==dirname($root) && !is_dir($root.'/backend')) $root=dirname($root);
if(!is_dir($root.'/backend')) {fwrite(STDERR,"Repository root not found\n"); exit(2);}
$test=$root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_os_ecosystem/php/test_backend_global_os_ecosystem.php';
if(!is_file($test)){fwrite(STDERR,"Missing Global OS PHP test: {$test}\n");exit(2);}
passthru(escapeshellarg(PHP_BINARY).' -l '.escapeshellarg($test),$status); if($status!==0) exit($status);
passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($test),$status); exit($status);
