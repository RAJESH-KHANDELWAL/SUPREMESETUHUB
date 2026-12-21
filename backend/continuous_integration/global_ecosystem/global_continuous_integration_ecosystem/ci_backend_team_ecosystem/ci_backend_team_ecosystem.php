<?php
$folder = basename(__DIR__);
if (!preg_match('/^ci_backend_(.+)_ecosystem$/', $folder, $match)) { fwrite(STDERR, "Unexpected CI folder name\\n"); exit(1); }
$domain = $match[1]; $root = null;
foreach ([__DIR__,dirname(__DIR__),dirname(__DIR__,2),dirname(__DIR__,3),dirname(__DIR__,4),dirname(__DIR__,5),dirname(__DIR__,6)] as $p) { if (is_dir($p.'/backend/'.$domain.'/global_ecosystem/global_'.$domain.'_ecosystem')) { $root=$p; break; } }
if ($root===null) { fwrite(STDERR,"Backend module not found: {$domain}\\n"); exit(1); }
$m=$root.'/backend/'.$domain.'/global_ecosystem/global_'.$domain.'_ecosystem';
foreach (['README.md','__init__.py','manager.py'] as $f) { if (!is_file($m.'/'.$f)) { fwrite(STDERR,"Missing required module file: {$f}\\n"); exit(1); } }
echo "Backend {$domain} CI passed\\n";
