<?php
declare(strict_types=1);
$root=__DIR__; while($root!==dirname($root) && !is_dir($root.'/backend')) $root=dirname($root);
if(!is_dir($root.'/backend')) {fwrite(STDERR,"Repository root not found\n");exit(2);}
$required=['backend/os/manager.py','backend/os/global_ecosystem/global_os_ecosystem/manager.py','backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/os/manager.py'];
foreach($required as $path){if(!is_file($root.'/'.$path)){fwrite(STDERR,"Missing OS component: {$path}\n");exit(1);}}
echo "Backend Global OS Ecosystem PHP checks: PASS".PHP_EOL;
