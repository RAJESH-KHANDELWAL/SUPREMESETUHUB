<?php
$root=null;
foreach ([__DIR__,dirname(__DIR__),dirname(__DIR__,2),dirname(__DIR__,3),dirname(__DIR__,4),dirname(__DIR__,5),dirname(__DIR__,6)] as $p) { if (is_dir($p.'/backend/role/global_ecosystem/global_role_ecosystem')) { $root=$p; break; } }
if ($root===null) { fwrite(STDERR,"Repository root/backend role module not found\\n"); exit(1); }
$m=$root.'/backend/role/global_ecosystem/global_role_ecosystem';
foreach (['README.md','__init__.py','manager.py'] as $f) { if (!is_file($m.'/'.$f)) { fwrite(STDERR,"Missing {$f}\\n"); exit(1); } }
echo "Backend role CI passed\\n";
