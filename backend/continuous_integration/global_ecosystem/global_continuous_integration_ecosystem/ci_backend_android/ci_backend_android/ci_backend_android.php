<?php
declare(strict_types=1);
$root=getcwd(); $suite=$root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_android_ecosystem/php';
$files=glob($suite.'/*.php')?:[]; if(!$files){fwrite(STDERR,"Android PHP tests missing\n");exit(2);}
foreach($files as $file){passthru(escapeshellarg(PHP_BINARY).' -l '.escapeshellarg($file),$status);if($status!==0)exit($status);passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($file),$status);if($status!==0)exit($status);}
