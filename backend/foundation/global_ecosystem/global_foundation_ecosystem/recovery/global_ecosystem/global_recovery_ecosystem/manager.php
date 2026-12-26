<?php
/** Backend Recovery Global Foundation Ecosystem manager. */
final class BackendRecoveryGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND RECOVERY GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'recovery';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/recovery/module.json';
    private const BACKEND_MANIFEST = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/recovery/module.json';

    private function repositoryRoot(): ?string {
        $directory = __DIR__;
        while ($directory !== dirname($directory)) {
            if (is_file($directory.'/'.self::ROOT_CONTRACT)) {
                return $directory;
            }
            $directory = dirname($directory);
        }
        return null;
    }

    private function manifestValid($manifest, string $layer, string $scope): bool {
        if (!is_array($manifest)) {
            return false;
        }
        $safety = $manifest['safety'] ?? null;
        return ($manifest['module_id'] ?? null) === self::COMPONENT
            && ($manifest['layer'] ?? null) === $layer
            && ($manifest['scope'] ?? null) === $scope
            && !empty($manifest['responsibilities'])
            && !empty($manifest['ownership_rules'])
            && is_array($safety)
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        if ($repositoryRoot === null) {
            return [
                'name'=>self::NAME,
                'version'=>self::VERSION,
                'status'=>'INCOMPLETE',
                'component'=>self::COMPONENT,
                'implementation_operations_enabled'=>false,
                'implementation_ready'=>false,
                'reason'=>'repository_root_not_found'
            ];
        }

        $backendPath = $repositoryRoot.'/'.self::BACKEND_MANIFEST;
        $rootPath = $repositoryRoot.'/'.self::ROOT_CONTRACT;
        $backend = is_file($backendPath) ? json_decode((string)file_get_contents($backendPath), true) : null;
        $root = is_file($rootPath) ? json_decode((string)file_get_contents($rootPath), true) : null;

        $backendValid = $this->manifestValid($backend, 'backend_foundation', 'backend')
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT;
        $rootValid = $this->manifestValid($root, 'global_foundation', 'global');
        $valid = $backendValid && $rootValid;

        return [
            'name'=>self::NAME,
            'version'=>self::VERSION,
            'status'=>$valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer'=>'backend',
            'component'=>self::COMPONENT,
            'backend_manifest_valid'=>$backendValid,
            'root_contract_valid'=>$rootValid,
            'implementation_operations_enabled'=>false,
            'implementation_ready'=>false,
            'implementation_status'=>'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract'=>self::ROOT_CONTRACT,
        ];
    }
}
