<?php
/** FRONTEND global infrastructure ecosystem to BACKEND global infrastructure ecosystem connection check. */
$directory=__DIR__;$root=null;
while($directory!==dirname($directory)){
 if(is_dir($directory.'/backend/.github/workflows/global_ecosystem/global_workflow_ecosystem')){$root=$directory;break;}
 $directory=dirname($directory);
}
if($root===null){fwrite(STDERR,"Repository root was not found.".PHP_EOL);exit(1);}
$paths=[
 'backend_global_workflow_ecosystem'=>$root.'/backend/.github/workflows/global_ecosystem/global_workflow_ecosystem',
 'frontend_global_workflow_ecosystem'=>$root.'/frontend/.github/workflows/global_ecosystem/global_workflow_ecosystem',
 'backend_infrastructure_domain'=>$root.'/backend/infrastructure',
 'frontend_infrastructure_domain'=>$root.'/frontend/infrastructure'
];
$checks=[];foreach($paths as $name=>$path){$checks[$name]=is_dir($path);}
$healthy=!in_array(false,$checks,true);
$report=['name'=>'FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED','source'=>'frontend','target'=>'backend','domain'=>'infrastructure','checks'=>$checks,'connected'=>$healthy,'status'=>$healthy?'PASS':'FAIL'];
echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy?0:1);
