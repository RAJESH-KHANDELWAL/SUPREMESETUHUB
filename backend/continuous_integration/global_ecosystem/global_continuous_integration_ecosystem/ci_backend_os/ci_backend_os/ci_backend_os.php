<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_file($root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.php') && dirname($root)!==$root) $root=dirname($root);
if (!is_file($root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.php')) { fwrite(STDERR,"Repository root not found\n"); exit(2); }
$name=basename(dirname(__DIR__));
if (!preg_match('/^ci_backend_(?:global_)?([a-z]+)(?:_ecosystem)?$/',$name,$m)) { fwrite(STDERR,"Invalid CI directory: {$name}\n"); exit(2); }
$domain = $m[1] === 'os' ? 'operating_system' : $m[1];
$package=$root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/'.$domain.'/global_ecosystem/global_'.$domain.'_ecosystem';
if (!is_dir($package)) { fwrite(STDERR,"Missing domain ecosystem: {$package}\n"); exit(2); }
$test=$root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.php';
$manager=$root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
foreach ([$test,$manager,$package.'/manager.php'] as $file) {
 if (!is_file($file)) { fwrite(STDERR,"Missing CI file: {$file}\n"); exit(2); }
 $status=0; passthru(escapeshellarg(PHP_BINARY).' -l '.escapeshellarg($file),$status); if($status!==0) exit($status);
}
$status=0; passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($test),$status); if($status!==0) exit($status);
echo strtoupper($name).": PASS\n";
