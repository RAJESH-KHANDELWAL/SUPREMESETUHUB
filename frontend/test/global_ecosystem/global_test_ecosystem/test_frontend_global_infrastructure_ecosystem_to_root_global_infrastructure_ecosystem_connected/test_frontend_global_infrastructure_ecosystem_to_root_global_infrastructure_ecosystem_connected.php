<?php
/** test_frontend_global_infrastructure_ecosystem_to_root_global_infrastructure_ecosystem_connected structural Infrastructure test. */
$directory=__DIR__; $root=null;
while($directory!==dirname($directory)){
 if(is_file($directory.'/infrastructure/manager.py')){$root=$directory;break;}
 $directory=dirname($directory);
}
if($root===null){fwrite(STDERR,"Repository root with Infrastructure manager was not found.".PHP_EOL);exit(1);}
$peer='frontend';
$checks=[
 'root_infrastructure_manager_python'=>is_file($root.'/infrastructure/manager.py'),
 'root_infrastructure_manager_php'=>is_file($root.'/infrastructure/manager.php'),
 'root_test_directory'=>is_dir($root.'/test'),
 $peer.'_infrastructure_manager_python'=>is_file($root.'/'.$peer.'/infrastructure/manager.py'),
 $peer.'_infrastructure_manager_php'=>is_file($root.'/'.$peer.'/infrastructure/manager.php'),
 $peer.'_test_directory'=>is_dir($root.'/'.$peer.'/test')
];
$healthy=!in_array(false,$checks,true);
$report=['name'=>'TEST_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED','area'=>'frontend','direction'=>'frontend_to_root','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy?0:1);
