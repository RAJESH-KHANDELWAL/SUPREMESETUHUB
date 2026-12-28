<?php
declare(strict_types=1);
/** Legacy 14-domain foundation contract. */
require_once dirname(__DIR__, 5).'/foundation/global_ecosystem/manager.php';
require_once dirname(__DIR__, 5).'/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
function assert_global_foundation_ecosystem(bool $condition,string $message):void{if(!$condition)throw new RuntimeException($message);}
$globalManager=new BackendGlobalEcosystemManager();$globalReport=$globalManager->health();
assert_global_foundation_ecosystem($globalReport['healthy']===true,'Backend Global Ecosystem health check failed');
$foundationManager=new BackendGlobalFoundationEcosystemManager();$report=$foundationManager->health();
assert_global_foundation_ecosystem($report['healthy']===true,'Backend Global Foundation Ecosystem health check failed');
assert_global_foundation_ecosystem($report['name']==='BACKEND GLOBAL FOUNDATION ECOSYSTEM','Unexpected manager name');
assert_global_foundation_ecosystem($report['expected_domain_count']===14,'Unexpected domain count');
assert_global_foundation_ecosystem($report['present_domain_count']===14,'Domain structure incomplete');
assert_global_foundation_ecosystem($report['implementation_status']==='STRUCTURE_SCAFFOLD_ONLY','Implementation status must be explicit');
assert_global_foundation_ecosystem($report['provider_operations_enabled']===false,'Provider operations must remain disabled');
echo "Backend Global Foundation Ecosystem PHP tests passed.\n";
echo "NESTED GLOBAL FOUNDATION PHP TEST: PASS\n";
