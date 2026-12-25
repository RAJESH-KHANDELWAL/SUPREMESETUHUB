<?php
declare(strict_types=1);
$d=__DIR__;$r=null;while($d!==dirname($d)){if(is_dir($d.'/backend')&&is_dir($d.'/frontend')){$r=$d;break;}$d=dirname($d);}
if($r===null){fwrite(STDERR,'Repository root not found'.PHP_EOL);exit(1);}
$c=[];
$c['root_directory']=is_dir($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$c['root_manager_py']=is_file($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py');
$c['root_manager_php']=is_file($r.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php');
$c['frontend_directory']=is_dir($r.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$c['frontend_manager_py']=is_file($r.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py');
$c['frontend_manager_php']=is_file($r.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php');
$ok=!in_array(false,$c,true);
echo json_encode(['direction'=>'root_to_frontend','checks'=>$c,'connected'=>$ok],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($ok?0:1);
