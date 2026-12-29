<?php
declare(strict_types=1);

final class DatabaseFoundationManager {
    public const NAME = 'BACKEND DATABASE FOUNDATION';
    public const VERSION = '1.1.0';
    public const COMPONENT_KEY = 'database';
    public const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/database/module.json';
    public const COUNTERPART = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/module.json';

    public function contract(): array {
        $dir = __DIR__;
        while (!is_file($dir.'/backend/'.self::ROOT_CONTRACT) || !is_file($dir.'/'.self::ROOT_CONTRACT)) {
            if (dirname($dir) === $dir) { throw new RuntimeException('Repository root for Backend Database could not be located'); }
            $dir = dirname($dir);
        }
        $backend = json_decode((string)file_get_contents(__DIR__.'/module.json'));
        $root = json_decode((string)file_get_contents($dir.'/'.self::ROOT_CONTRACT));
        $counterpart = is_file($dir.'/'.self::COUNTERPART);
        $rootValid = is_object($root) && ($root->module_id ?? null) === self::COMPONENT_KEY
            && ($root->layer ?? null) === 'global_foundation' && ($root->scope ?? null) === 'global'
            && !empty($root->responsibilities) && !empty($root->ownership_rules) && is_object($root->safety ?? null);
        $backendValid = is_object($backend) && ($backend->module_id ?? null) === self::COMPONENT_KEY
            && ($backend->layer ?? null) === 'backend_foundation' && ($backend->scope ?? null) === 'backend'
            && ($backend->root_contract ?? null) === self::ROOT_CONTRACT && ($backend->counterpart ?? null) === self::COUNTERPART
            && !empty($backend->responsibilities) && !empty($backend->ownership_rules) && is_object($backend->safety ?? null)
            && $counterpart;
        return ['component_key'=>self::COMPONENT_KEY, 'backend_manifest_valid'=>$backendValid && $rootValid,
            'root_contract_valid'=>$rootValid, 'counterpart_manifest_exists'=>$counterpart,
            'root_contract'=>self::ROOT_CONTRACT, 'responsibilities'=>$backend->responsibilities ?? [],
            'ownership_rules'=>$backend->ownership_rules ?? [], 'implementation_operations_enabled'=>false];
    }

    public function status(): array {
        $contract = $this->contract();
        return ['name'=>self::NAME, 'version'=>self::VERSION,
            'status'=>$contract['backend_manifest_valid'] ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'implementation_status'=>'CONTRACT_AND_INTEGRATION_SCAFFOLD', 'contract'=>$contract];
    }
}
