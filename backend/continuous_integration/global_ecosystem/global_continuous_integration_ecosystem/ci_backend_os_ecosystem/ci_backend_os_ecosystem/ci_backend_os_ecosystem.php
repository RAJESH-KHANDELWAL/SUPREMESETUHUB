<?php
declare(strict_types=1);
$root=getcwd();$suite=$root.'/backend/test/global_ecosystem/global_test_ecosystem/test_backend_os_ecosystem/php';$files=glob($suite.'/*.php')?:[];if(!$files){fwrite(STDERR,"OS PHP tests missing\n");exit(2);}foreach($files as $f){passthru(escapeshellarg(PHP_BINARY).' -l '.escapeshellarg($f),$s);if($s!==0)exit($s);passthru(escapeshellarg(PHP_BINARY).' '.escapeshellarg($f),$s);if($s!==0)exit($s);}
