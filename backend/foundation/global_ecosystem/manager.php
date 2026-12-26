<?php
/** Backend Global Ecosystem PHP bridge with matching structural health checks. */
final class BackendGlobalEcosystemManager {
 public const NAME='BACKEND GLOBAL ECOSYSTEM';
 public const VERSION='1.2.0';

 public function health(): array {
  $p=__DIR__;
  $f=$p.'/global_foundation_ecosystem';
  $legacyDomains=['audit','core','dependencies','file_manager','identity','registry','security'];
  $checks=[
   'package_init'=>is_file($p.'/__init__.py'),
   'manager_python'=>is_file($p.'/manager.py'),
   'manager_php'=>is_file($p.'/manager.php'),
   'global_foundation_ecosystem'=>is_dir($f),
  ];
  $consolidated=true;
  foreach($legacyDomains as $name){
   if(file_exists($p.'/'.$name)){
    $consolidated=false;
    break;
   }
  }
  $checks['foundation_domains_consolidated']=$consolidated;
  $healthy=!in_array(false,$checks,true);
  return [
   'name'=>self::NAME,
   'version'=>self::VERSION,
   'status'=>$healthy?'READY':'INCOMPLETE',
   'checks'=>$checks,
   'healthy'=>$healthy,
  ];
 }
}
