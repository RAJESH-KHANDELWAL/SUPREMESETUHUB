<?php
/** BACKEND GLOBAL FOUNDATION ECOSYSTEM TO ROOT GLOBAL FOUNDATION ECOSYSTEM connection check (backend/continuous_integration). */
$directory=__DIR__; $root=null;
while($directory!==dirname($directory)){
 $r=$directory.'/foundation/global_ecosystem/global_foundation_ecosystem';
 $b=$directory.'/backend/foundation/global_ecosystem/global_foundation_ecosystem';
 if(is_dir($r)&&is_dir($b)){$root=$directory;break;}
 $directory=dirname($directory);
}
if($root===null){fwrite(STDERR,"Repository root containing both Global Foundation Ecosystems was not found.".PHP_EOL);exit(1);}
$checks=[
 'root_global_foundation_ecosystem'=>is_dir($root.'/foundation/global_ecosystem/global_foundation_ecosystem'),
 'backend_global_foundation_ecosystem'=>is_dir($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem'),
 'backend_global_foundation_manager_python'=>is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
 'backend_global_foundation_manager_php'=>is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
 'root_area'=>is_dir($root.'/'."backend/continuous_integration"),
 'backend_area'=>is_dir($root.'/backend/'."backend/continuous_integration"),
];
$healthy=!in_array(false,$checks,true);
$report=['name'=>"BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_ROOT_GLOBAL_FOUNDATION_ECOSYSTEM",'area'=>"backend/continuous_integration",'direction'=>"backend_to_root",'checks'=>$checks,'connected'=>$healthy];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy?0:1);
