<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) throw new RuntimeException('Repository root not found'); $root = $parent; }
require_once $root.'/backend/foundation/global_ecosystem/manager.php';
require_once $root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
function assert_global_foundation_ecosystem(bool $condition,string $message):void{if(!$condition)throw new RuntimeException($message);}
$globalManager=new BackendGlobalEcosystemManager();$globalReport=$globalManager->health();
assert_global_foundation_ecosystem($globalReport['healthy']===true,'Backend Global Ecosystem health check failed');
$foundationManager=new BackendGlobalFoundationEcosystemManager();$report=$foundationManager->health();
assert_global_foundation_ecosystem($report['healthy']===true,'Backend Global Foundation Ecosystem health check failed');
assert_global_foundation_ecosystem($report['name']==='BACKEND GLOBAL FOUNDATION ECOSYSTEM','Unexpected manager name');
assert_global_foundation_ecosystem($report['expected_domain_count']===22,'Unexpected domain count');
assert_global_foundation_ecosystem($report['present_domain_count']===22,'Domain structure incomplete');
assert_global_foundation_ecosystem($report['implementation_status']==='MIXED_INTEGRATION_AND_SCAFFOLD','Implementation status must be explicit');
assert_global_foundation_ecosystem($report['provider_operations_enabled']===false,'Provider operations must remain disabled');
echo "Backend Global Foundation Ecosystem PHP tests passed.\n";

assert_global_foundation_ecosystem(is_array($report['checks'] ?? null),'Health checks missing');
