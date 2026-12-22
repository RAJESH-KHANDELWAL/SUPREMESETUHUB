<?php
declare(strict_types=1);
$runner=dirname(__DIR__,2).'/backend/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php';
if(!is_file($runner)){fwrite(STDERR,"Backend Google STORAGE runner missing.\n");exit(2);}
$p=proc_open([PHP_BINARY,$runner,...array_slice($argv,1)],[0=>STDIN,1=>STDOUT,2=>STDERR],$pipes,dirname(__DIR__,2));
if(!is_resource($p)){fwrite(STDERR,"Unable to start backend Google STORAGE CI.\n");exit(2);} exit(proc_close($p));
