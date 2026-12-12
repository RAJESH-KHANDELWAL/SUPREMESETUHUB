<?php
declare(strict_types=1);
$runner=dirname(__DIR__,3).'/backend/continuous_integration/ci_google_ecosystem/ci_google_database_ecosystem/ci_google_database_ecosystem.php';
if(!is_file($runner)){fwrite(STDERR,"Backend Google DATABASE runner missing.\n");exit(2);}
$p=proc_open([PHP_BINARY,$runner,...array_slice($argv,1)],[0=>STDIN,1=>STDOUT,2=>STDERR],$pipes,dirname(__DIR__,3));
if(!is_resource($p)){fwrite(STDERR,"Unable to start backend Google DATABASE CI.\n");exit(2);} exit(proc_close($p));
