<?php
/** Backend Foundation PHP manager with six directional connection checks. */
final class BackendFoundationManager {
 public const NAME='BACKEND FOUNDATION'; public const VERSION='1.2.0';
 public function health(): array {
  $root=dirname(__DIR__,2); $foundation=$root.'/backend/foundation'; $cp=$foundation.'/architecture_contract.json';
  $contract=is_file($cp)?json_decode((string)file_get_contents($cp),true):null;
  $checks=[
   'foundation_package'=>is_file($foundation.'/__init__.py'),
   'foundation_manager_python'=>is_file($foundation.'/manager.py'),
   'foundation_manager_php'=>is_file($foundation.'/manager.php'),
   'architecture_contract'=>is_file($cp),
   'architecture_contract_valid'=>is_array($contract)&&($contract['layer']??null)==='backend',
   'global_ecosystem'=>is_dir($foundation.'/global_ecosystem'),
   'root_foundation_manager_python'=>is_file($root.'/foundation/manager.py'),
   'root_foundation_manager_php'=>is_file($root.'/foundation/manager.php'),
   'frontend_foundation_manager_python'=>is_file($root.'/frontend/foundation/manager.py'),
   'frontend_foundation_manager_php'=>is_file($root.'/frontend/foundation/manager.php')];
  $directions=["backend_foundation_to_root_foundation_connected","root_foundation_to_backend_foundation_connected","backend_foundation_to_frontend_foundation_connected","frontend_foundation_to_backend_foundation_connected","frontend_foundation_to_root_foundation_connected","root_foundation_to_frontend_foundation_connected"];
  foreach($directions as $folder){$p=$foundation.'/'.$folder;$checks[$folder.'_folder']=is_dir($p);$checks[$folder.'_python']=is_file($p.'/'.$folder.'.py');$checks[$folder.'_php']=is_file($p.'/'.$folder.'.php');}
  $healthy=!in_array(false,$checks,true);
  return ['name'=>self::NAME,'version'=>self::VERSION,'status'=>$healthy?'READY':'INCOMPLETE','checks'=>$checks,'healthy'=>$healthy,'contract'=>$contract?:[]];
 }
}
