<?php
declare(strict_types=1);
$python=getenv('PYTHON')?: (PHP_OS_FAMILY==='Windows'?'python':'python3');
$runner=dirname(__DIR__).'/ci_google_ecosystem/ci_google_ecosystem.py';
if(!is_file($runner)){fwrite(STDERR,"Shared Google ecosystem runner missing.\n");exit(2);}
$p=proc_open([$python,$runner,'database'],[0=>STDIN,1=>STDOUT,2=>STDERR],$pipes,dirname(__DIR__,2));
if(!is_resource($p)){fwrite(STDERR,"Unable to start Google DATABASE CI.\n");exit(2);} exit(proc_close($p));
