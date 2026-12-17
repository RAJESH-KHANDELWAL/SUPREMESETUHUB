<?php
declare(strict_types=1);
$root = dirname(__DIR__, 4);
while (!is_file($root . '/backend/test/test_backend_global_foundation_ecosystem.php') && dirname($root) !== $root) $root = dirname($root);
$test=$root.'/backend/test/test_backend_global_foundation_ecosystem.php';
$manager=$root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
foreach([$test,$manager] as $file) {
 if(!is_file($file)){fwrite(STDERR,"Missing CI file: {$file}\n");exit(2);}
 $status=0;passthru(escapeshellarg(PHP_BINARY).' -l '.escapeshellarg($file),$status);if($status!==0)exit($status);
}
$status=0;passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($test),$status);if($status!==0)exit($status);
echo "BACKEND GLOBAL FOUNDATION ECOSYSTEM CI: PASS\n";
