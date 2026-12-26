<?php
/** Backend Foundation PHP manager with six directional connection checks. */
final class BackendFoundationManager {
 public const NAME='BACKEND FOUNDATION';
 public const VERSION='1.6.0';

 public function health(): array {
  $root=dirname(__DIR__,2);
  $foundation=$root.'/backend/foundation';
  $contractPath=$foundation.'/architecture_contract.json';
  $contract=is_file($contractPath)?json_decode((string)file_get_contents($contractPath),true):null;
  $workModesPolicy=is_array($contract)?($contract['work_modes_and_client_boundaries_policy']??[]):[];
  $workModeKeys=['principle','engagement_modes','family_and_team_work','client_customer_boundaries','adult_only_services','prohibited_conduct','choice_and_safety','legal_compliance'];
  $workModesPolicyValid=is_array($workModesPolicy);
  foreach($workModeKeys as $key){if(empty($workModesPolicy[$key])){$workModesPolicyValid=false;}}
  if(!is_array($workModesPolicy['engagement_modes']??null)||count($workModesPolicy['engagement_modes'])===0){$workModesPolicyValid=false;}
  $adultPolicy=is_array($contract)?($contract['adult_personal_freedom_and_workplace_policy']??[]):[];
  $adultPolicyKeys=['principle','adult_only','consent','nudity_and_privacy','workplace_boundaries','equality','lawful_scope','enforcement'];
  $adultPolicyValid=is_array($adultPolicy);
  foreach($adultPolicyKeys as $key){if(empty($adultPolicy[$key])){$adultPolicyValid=false;}}
  $policy=is_array($contract)?($contract['work_assignment_policy']??[]):[];
  $rules=is_array($policy)?($policy['assignment_rules']??[]):[];
  $expectations=is_array($policy)?($policy['execution_expectations']??[]):[];
  $checks=[
   'foundation_package'=>is_file($foundation.'/__init__.py'),
   'foundation_manager_python'=>is_file($foundation.'/manager.py'),
   'foundation_manager_php'=>is_file($foundation.'/manager.php'),
   'architecture_contract'=>is_file($contractPath),
   'architecture_contract_valid'=>is_array($contract)&&($contract['layer']??null)==='backend',
   'work_modes_and_client_boundaries_policy_valid'=>$workModesPolicyValid,
   'adult_personal_freedom_policy_valid'=>$adultPolicyValid,
   'work_assignment_policy_valid'=>is_array($policy)
    && !empty($policy['principle'])
    && is_array($rules)&&count($rules)>0
    && is_array($expectations)&&count($expectations)>0
    && !empty($policy['voluntary_support']),
   'global_ecosystem'=>is_dir($foundation.'/global_ecosystem'),
   'global_ecosystem_manager_python'=>is_file($foundation.'/global_ecosystem/manager.py'),
   'global_ecosystem_manager_php'=>is_file($foundation.'/global_ecosystem/manager.php'),
   'global_foundation_ecosystem_manager_python'=>is_file($foundation.'/global_ecosystem/global_foundation_ecosystem/manager.py'),
   'global_foundation_ecosystem_manager_php'=>is_file($foundation.'/global_ecosystem/global_foundation_ecosystem/manager.php'),
   'root_foundation_manager_python'=>is_file($root.'/foundation/manager.py'),
   'root_foundation_manager_php'=>is_file($root.'/foundation/manager.php'),
   'frontend_foundation_manager_python'=>is_file($root.'/frontend/foundation/manager.py'),
   'frontend_foundation_manager_php'=>is_file($root.'/frontend/foundation/manager.php')];
  $directions=[
   'backend_foundation_to_root_foundation_connected',
   'root_foundation_to_backend_foundation_connected',
   'backend_foundation_to_frontend_foundation_connected',
   'frontend_foundation_to_backend_foundation_connected',
   'frontend_foundation_to_root_foundation_connected',
   'root_foundation_to_frontend_foundation_connected'];
  foreach($directions as $folder){
   $path=$foundation.'/'.$folder;
   $checks[$folder.'_folder']=is_dir($path);
   $checks[$folder.'_python']=is_file($path.'/'.$folder.'.py');
   $checks[$folder.'_php']=is_file($path.'/'.$folder.'.php');
  }
  $healthy=!in_array(false,$checks,true);
  return [
   'name'=>self::NAME,
   'version'=>self::VERSION,
   'status'=>$healthy?'READY':'INCOMPLETE',
   'checks'=>$checks,
   'healthy'=>$healthy,
   'contract'=>is_array($contract)?$contract:[]
  ];
 }
}
