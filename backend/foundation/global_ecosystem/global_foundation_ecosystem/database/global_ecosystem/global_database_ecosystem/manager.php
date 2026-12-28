<?php
/** Backend Database Global Foundation Ecosystem manager. */
final class BackendDatabaseGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND DATABASE GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.1.0';
    private const COMPONENT = 'database';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/database/module.json';
    private const COUNTERPART = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/module.json';

    private function repositoryRoot(): ?string {
        $directory = __DIR__;
        while ($directory !== dirname($directory)) {
            if (is_file($directory.'/backend/'.self::ROOT_CONTRACT) && is_file($directory.'/'.self::ROOT_CONTRACT)) {
                return $directory;
            }
            $directory = dirname($directory);
        }
        return null;
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        if ($repositoryRoot === null) {
            return ['name'=>self::NAME, 'version'=>self::VERSION, 'status'=>'INCOMPLETE', 'component'=>self::COMPONENT, 'implementation_operations_enabled'=>false, 'reason'=>'repository_root_not_found'];
        }
        $backendPath = $repositoryRoot.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/database/module.json';
        $rootPath = $repositoryRoot.'/'.self::ROOT_CONTRACT;
        $counterpartPath = $repositoryRoot.'/'.self::COUNTERPART;
        $backend = is_file($backendPath) ? json_decode((string)file_get_contents($backendPath), true) : null;
        $root = is_file($rootPath) ? json_decode((string)file_get_contents($rootPath), true) : null;
        $valid = is_array($backend) && is_array($root) && is_file($counterpartPath)
            && ($backend['module_id'] ?? null) === self::COMPONENT
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT
            && ($backend['counterpart'] ?? null) === self::COUNTERPART
            && !empty($backend['responsibilities'])
            && !empty($backend['ownership_rules'])
            && is_array($backend['safety'] ?? null)
            && ($root['module_id'] ?? null) === self::COMPONENT
            && ($root['layer'] ?? null) === 'global_foundation'
            && ($root['scope'] ?? null) === 'global'
            && !empty($root['responsibilities'])
            && !empty($root['ownership_rules'])
            && is_array($root['safety'] ?? null);
        return [
            'name'=>self::NAME,
            'version'=>self::VERSION,
            'status'=>$valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer'=>'backend',
            'component'=>self::COMPONENT,
            'implementation_operations_enabled'=>false,
            'implementation_status'=>'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract'=>self::ROOT_CONTRACT,
        ];
    }
}
