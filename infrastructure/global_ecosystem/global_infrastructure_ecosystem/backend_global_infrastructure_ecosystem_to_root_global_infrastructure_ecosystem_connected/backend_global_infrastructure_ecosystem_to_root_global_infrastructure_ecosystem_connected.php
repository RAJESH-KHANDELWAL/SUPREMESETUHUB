<?php
/** BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED connection check. */
$directory=__DIR__; $root=null;
while($directory!==dirname($directory)){
 $r=$directory.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem';
 $b=$directory.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem';
 if(is_dir($r)&&is_dir($b)){$root=$directory;break;}
 $directory=dirname($directory);
}
if($root===null){fwrite(STDERR,"Repository root containing both Global Infrastructure Ecosystems was not found.".PHP_EOL);exit(1);}
$checks=[
 'root_global_infrastructure_ecosystem'=>is_dir($root.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
 'backend_global_infrastructure_ecosystem'=>is_dir($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
 'backend_global_infrastructure_manager_python'=>is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
 'backend_global_infrastructure_manager_php'=>is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
];
$healthy=!in_array(false,$checks,true);
$report=['name'=>"BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED",'area'=>"php",'direction'=>"backend_to_root",'checks'=>$checks,'connected'=>$healthy];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy?0:1);
