<?php
declare(strict_types=1);$root=getcwd();foreach(['backend/os/manager.py','backend/os/global_ecosystem/global_os_ecosystem/manager.py'] as $p){if(!is_file($root.'/'.$p)){fwrite(STDERR,"Missing {$p}\n");exit(1);}}echo "Repository Global OS PHP checks: PASS".PHP_EOL;
