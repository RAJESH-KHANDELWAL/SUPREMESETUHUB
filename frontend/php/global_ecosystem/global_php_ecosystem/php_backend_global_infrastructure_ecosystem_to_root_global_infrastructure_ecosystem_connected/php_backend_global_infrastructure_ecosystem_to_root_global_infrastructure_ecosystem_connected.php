<?php
declare(strict_types=1);
$d=__DIR__;$r=null;while($d!==dirname($d)){if(is_dir($d.'/backend')&&is_dir($d.'/frontend')){$r=$d;break;}$d=dirname($d);}
if($r===null){fwrite(STDERR,'Repository root not found'.PHP_EOL);exit(1);}
$c=[];
$c['backend_directory']=is_dir($r.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$c['backend_manager_py']=is_file($r.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py');
$c['backend_manager_php']=is_file($r.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php');
$c['root_directory']=is_dir($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$c['root_manager_py']=is_file($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py');
$c['root_manager_php']=is_file($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php');
$ok=!in_array(false,$c,true);
echo json_encode(['direction'=>'backend_to_root','checks'=>$c,'connected'=>$ok],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($ok?0:1);
