<?php
/** ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED structural Global Infrastructure Ecosystem connection check (php). */
$directory=__DIR__; $root=null;
while($directory!==dirname($directory)){
 if(is_file($directory.'/infrastructure/manager.py')&&is_file($directory.'/frontend/infrastructure/manager.py')){$root=$directory;break;}
 $directory=dirname($directory);
}
if($root===null){fwrite(STDERR,"Repository root with Root and Frontend Infrastructure managers was not found.".PHP_EOL);exit(1);}
$checks=[
 'root_global_infrastructure_ecosystem'=>is_dir($root.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
 'frontend_global_infrastructure_ecosystem'=>is_dir($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
 'frontend_global_infrastructure_manager_python'=>is_file($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
 'frontend_global_infrastructure_manager_php'=>is_file($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
 'root_area'=>is_dir($root.'/php'),
 'frontend_area'=>is_dir($root.'/frontend/php'),
];
$healthy=!in_array(false,$checks,true);
$report=['name'=>'ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED','area'=>'php','direction'=>'root_to_frontend','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;exit($healthy?0:1);
