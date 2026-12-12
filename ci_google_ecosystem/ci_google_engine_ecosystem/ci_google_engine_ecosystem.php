<?php
declare(strict_types=1);
$runner=dirname(__DIR__,2).'/backend/ci_google_ecosystem/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php';
if(!is_file($runner)){fwrite(STDERR,"Backend Google ENGINE CI runner missing.\n");exit(2);}
$command=[PHP_BINARY,$runner,...array_slice($argv,1)];
$p=proc_open($command,[0=>STDIN,1=>STDOUT,2=>STDERR],$pipes,dirname(__DIR__,2));
if(!is_resource($p)){fwrite(STDERR,"Unable to start backend Google ENGINE CI.\n");exit(2);} exit(proc_close($p));
