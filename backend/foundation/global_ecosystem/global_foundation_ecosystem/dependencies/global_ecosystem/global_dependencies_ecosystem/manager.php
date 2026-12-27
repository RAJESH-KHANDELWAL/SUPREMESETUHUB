<?php
/** Backend Dependencies Global Foundation Ecosystem manager. */
final class BackendDependenciesGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND DEPENDENCIES GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'dependencies';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json';
    private const ROOT_COUNTERPART = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/dependencies/module.json';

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

    private function readManifest(string $path): ?array {
        if (!is_file($path) || !is_readable($path)) {
            return null;
        }
        $content = file_get_contents($path);
        if ($content === false) {
            return null;
        }
        $manifest = json_decode($content, true);
        return is_array($manifest) ? $manifest : null;
    }

    private function hasRequiredSafety(array $manifest): bool {
        $safety = $manifest['safety'] ?? null;
        return is_array($safety)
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
                'backend_manifest_valid'=>false,
                'root_contract_valid'=>false,
                'implementation_operations_enabled'=>false,
                'reason'=>'repository_root_not_found'
            ];
        }

        $backend = $this->readManifest(
            $repositoryRoot.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json'
        );
        $root = $this->readManifest($repositoryRoot.'/'.self::ROOT_CONTRACT);

        $backendValid = is_array($backend)
            && ($backend['module_id'] ?? null) === self::COMPONENT
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT
            && is_array($backend['responsibilities'] ?? null)
            && !empty($backend['responsibilities'])
            && is_array($backend['ownership_rules'] ?? null)
            && !empty($backend['ownership_rules'])
            && $this->hasRequiredSafety($backend);

        $rootValid = is_array($root)
            && ($root['module_id'] ?? null) === self::COMPONENT
            && ($root['layer'] ?? null) === 'global_foundation'
            && ($root['scope'] ?? null) === 'global'
            && ($root['counterpart'] ?? null) === self::ROOT_COUNTERPART
            && is_array($root['responsibilities'] ?? null)
            && !empty($root['responsibilities'])
            && is_array($root['ownership_rules'] ?? null)
            && !empty($root['ownership_rules'])
            && $this->hasRequiredSafety($root);

        return [
            'name'=>self::NAME,
            'version'=>self::VERSION,
            'status'=>($backendValid && $rootValid) ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer'=>'backend',
            'component'=>self::COMPONENT,
            'backend_manifest_valid'=>$backendValid,
            'root_contract_valid'=>$rootValid,
            'implementation_operations_enabled'=>false,
            'implementation_status'=>'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract'=>self::ROOT_CONTRACT
        ];
    }
}
