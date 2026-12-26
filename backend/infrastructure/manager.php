<?php
/** Backend Infrastructure structural health manager. */
final class BackendInfrastructureManager {
 public const NAME='BACKEND INFRASTRUCTURE'; public const VERSION='1.3.0';
 private const CONNECTIONS=[
  'backend_infrastructure_to_root_infrastructure_connected',
  'root_infrastructure_to_backend_infrastructure_connected',
  'frontend_infrastructure_to_root_infrastructure_connected',
  'root_infrastructure_to_frontend_infrastructure_connected',
  'backend_infrastructure_to_frontend_infrastructure_connected',
  'frontend_infrastructure_to_backend_infrastructure_connected',
 ];
 private const DOMAINS=['backup','billing','content_delivery_network','containers','database','domain_name_system','domains','email','file_transfer_protocol','firewall','hosting','ip_address_management','load_balancer','model','monitoring','network','object_storage','security','server','transport_layer_security','storage'];
 public function health(): array {
  $root=__DIR__; $eco=$root.'/global_ecosystem/global_infrastructure_ecosystem'; $modules=$eco.'/modules'; $checks=[];
  foreach(['__init__.py','controller.py','repository.py','service.py','hostinger_catalog.py'] as $n) $checks['canonical_module_'.$n]=is_file($modules.'/'.$n);
  $checks['root_compatibility_package']=is_file($root.'/__init__.py');
  $checks['global_ecosystem_entry_manager']=is_file($root.'/global_ecosystem/manager.py');
  $checks['global_ecosystem_manager']=is_file($eco.'/manager.py');
  $checks['global_ecosystem_manager_php']=is_file($eco.'/manager.php');
  $bg=dirname($root).'/global_ecosystem';
  $checks['backend_global_hostinger_api']=is_file($bg.'/global_hosting_ecosystem/hostinger_api.py');
  $checks['backend_global_nsfwinfra']=is_file($bg.'/nsfwinfra_ecosystem/nsfwinfra.py');
  foreach(self::CONNECTIONS as $f){$base=$root.'/'.$f;$checks[$f.'_directory']=is_dir($base);$checks[$f.'_python']=is_file($base.'/'.$f.'.py');$checks[$f.'_php']=is_file($base.'/'.$f.'.php');}
  $domainChecks=[];
  foreach(self::DOMAINS as $d){
   $dr=$eco.'/'.$d;
   $domainChecks[$d]=is_dir($dr)&&is_file($dr.'/__init__.py')&&is_file($dr.'/global_ecosystem/__init__.py');
   $checks['domain_'.$d]=$domainChecks[$d];
   $pkg=$dr.'/global_ecosystem/global_'.$d.'_ecosystem';
   $checks['domain_package_'.$d]=is_dir($pkg)&&is_file($pkg.'/__init__.py');
  }
  $healthy=!in_array(false,$checks,true); $present=0;
  foreach(self::CONNECTIONS as $f) if($checks[$f.'_directory']&&$checks[$f.'_python']&&$checks[$f.'_php']) $present++;
  return ['name'=>self::NAME,'version'=>self::VERSION,'status'=>$healthy?'READY':'INCOMPLETE',
   'expected_connection_count'=>count(self::CONNECTIONS),'present_connection_count'=>$present,
   'expected_domain_count'=>count(self::DOMAINS),'present_domain_count'=>count(array_filter($domainChecks)),
   'domain_checks'=>$domainChecks,'checks'=>$checks,'healthy'=>$healthy,'provider_operations_enabled'=>false];
 }
}
if(PHP_SAPI==='cli'&&realpath($_SERVER['SCRIPT_FILENAME']??'')===__FILE__){$r=(new BackendInfrastructureManager())->health();echo json_encode($r,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;exit($r['healthy']?0:1);}
