<?php
declare(strict_types=1);$root=getcwd();foreach(['backend/os/manager.py','backend/os/__init__.py'] as $p){if(!is_file($root.'/'.$p)){fwrite(STDERR,"Missing {$p}\n");exit(1);}}echo "Backend OS PHP checks: PASS".PHP_EOL;
