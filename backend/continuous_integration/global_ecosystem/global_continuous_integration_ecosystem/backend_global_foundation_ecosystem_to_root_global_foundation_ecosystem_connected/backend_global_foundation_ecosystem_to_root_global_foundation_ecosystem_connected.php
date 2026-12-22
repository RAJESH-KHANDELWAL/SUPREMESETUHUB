<?php
declare(strict_types=1);
/** Structural connection check: backend_to_root. */
$area="continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"; $direction="backend_to_root";
$cursor=__DIR__; $root=null;
while(true){if(is_dir($cursor.'/foundation/global_ecosystem/global_foundation_ecosystem') && is_dir($cursor.'/backend/foundation/global_ecosystem/global_foundation_ecosystem')){$root=$cursor;break;}$parent=dirname($cursor);if($parent===$cursor)break;$cursor=$parent;}
if($root===null){echo json_encode(['connected'=>false,'error'=>'Repository or Global Foundation Ecosystem path not found'],JSON_PRETTY_PRINT).PHP_EOL;exit(1);}
$checks=[
'root_global_foundation_ecosystem'=>is_dir($root.'/foundation/global_ecosystem/global_foundation_ecosystem'),
'backend_global_foundation_ecosystem'=>is_dir($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem'),
'backend_manager_py'=>is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
'backend_manager_php'=>is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
'root_area'=>is_dir($root.'/'.$area),'backend_area'=>is_dir($root.'/backend/'.$area)];
$connected=!in_array(false,$checks,true);
echo json_encode(['direction'=>$direction,'area'=>$area,'checks'=>$checks,'connected'=>$connected],JSON_PRETTY_PRINT).PHP_EOL;exit($connected?0:1);
