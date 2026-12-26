<?php
declare(strict_types=1);
/** PHP contract health adapter for Backend REDATABASE Global Ecosystem. */
final class GlobalRedatabaseEcosystemManager {
    public const NAME = 'BACKEND REDATABASE GLOBAL ECOSYSTEM';
    public const VERSION = '1.1.0';
    private const COMPONENT = 'redatabase';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/redatabase/module.json';
    private const BACKEND_MANIFEST = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/redatabase/module.json';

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

    public function health(): array {
        $root = $this->repositoryRoot();
        if ($root === null) {
            return [
                'name'=>self::NAME,
                'version'=>self::VERSION,
                'status'=>'INCOMPLETE',
                'component_key'=>self::COMPONENT,
                'implementation_ready'=>false,
                'provider_operations_enabled'=>false,
                'healthy'=>false,
                'reason'=>'repository_root_not_found'
            ];
        }

        $backendPath = $root.'/'.self::BACKEND_MANIFEST;
        $rootPath = $root.'/'.self::ROOT_CONTRACT;
        $backend = is_file($backendPath) ? json_decode((string)file_get_contents($backendPath), true) : null;
        $rootManifest = is_file($rootPath) ? json_decode((string)file_get_contents($rootPath), true) : null;

        $backendValid = $this->manifestValid($backend, 'backend_foundation', 'backend')
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT;
        $rootValid = $this->manifestValid($rootManifest, 'global_foundation', 'global');
        $healthy = $backendValid && $rootValid;

        return [
            'name'=>self::NAME,
            'version'=>self::VERSION,
            'component_key'=>self::COMPONENT,
            'status'=>$healthy ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'backend_manifest_valid'=>$backendValid,
            'root_contract_valid'=>$rootValid,
            'implementation_ready'=>false,
            'provider_operations_enabled'=>false,
            'healthy'=>$healthy
        ];
    }
}
