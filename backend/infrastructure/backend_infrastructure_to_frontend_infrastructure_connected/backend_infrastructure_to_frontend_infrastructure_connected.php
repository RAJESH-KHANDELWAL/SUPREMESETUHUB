<?php
/** BACKEND_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED direct Infrastructure structure check. */
$directory=__DIR__; $root=null;
while ($directory!==dirname($directory)) {
    if (is_file($directory.'/infrastructure/manager.py')) { $root=$directory; break; }
    $directory=dirname($directory);
}
if ($root===null) { fwrite(STDERR,"Repository root with Infrastructure manager was not found.".PHP_EOL); exit(1); }
$layers=['root'=>$root.'/infrastructure','backend'=>$root.'/backend/infrastructure','frontend'=>$root.'/frontend/infrastructure'];
$checks=[];
foreach (['backend','frontend'] as $layer) {
    $base=$layers[$layer]; $category=$layer==='root'?$root:$root.'/'.$layer;
    $checks[$layer.'_infrastructure_directory']=is_dir($base);
    $checks[$layer.'_infrastructure_manager_python']=is_file($base.'/manager.py');
    $checks[$layer.'_infrastructure_manager_php']=is_file($base.'/manager.php');
    $checks[$layer.'_python_category']=is_dir($category.'/py');
    $checks[$layer.'_php_category']=is_dir($category.'/php');
}
$healthy=!in_array(false,$checks,true);
$report=['name'=>'BACKEND_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED','direction'=>'backend_to_frontend','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy?0:1);
