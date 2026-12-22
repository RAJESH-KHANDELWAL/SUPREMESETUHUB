<?php
$ciFolder = dirname(__DIR__, 2); $folder = basename($ciFolder);
if (!preg_match('/^ci_backend_(.+)_ecosystem$/', $folder, $match)) { fwrite(STDERR,"Unexpected CI folder\\n"); exit(1); }
$domain=$match[1]; $root=null;
foreach ([$ciFolder,dirname($ciFolder),dirname($ciFolder,2),dirname($ciFolder,3),dirname($ciFolder,4),dirname($ciFolder,5),dirname($ciFolder,6),dirname($ciFolder,7)] as $p) { if (is_dir($p.'/backend/'.$domain.'/global_ecosystem/global_'.$domain.'_ecosystem')) {$root=$p;break;} }
if ($root===null) {fwrite(STDERR,"Backend module not found\\n");exit(1);}
$m=$root.'/backend/'.$domain.'/global_ecosystem/global_'.$domain.'_ecosystem';
foreach (['README.md','__init__.py','manager.py'] as $f) {if (!is_file($m.'/'.$f)) {fwrite(STDERR,"Missing {$f}\\n");exit(1);}}
echo "Backend domain contract passed\\n";
