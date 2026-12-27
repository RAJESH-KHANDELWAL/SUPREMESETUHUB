<?php
/** Backend Core Global Foundation Ecosystem contract manager. */
final class BackendCoreGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND CORE GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'core';
    private const ROOT_RELATIVE = 'foundation/global_ecosystem/global_foundation_ecosystem/core/module.json';
    private const BACKEND_RELATIVE = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/core/module.json';
    private const INFRASTRUCTURE_RELATIVE = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/core/module.json';

    private function readManifest(string $path): array {
        if (!is_file($path) || !is_readable($path)) {
            return [];
        }
        $contents = file_get_contents($path);
        if ($contents === false) {
            return [];
        }
        $data = json_decode($contents, true);
        return is_array($data) ? $data : [];
    }

    private function validSafety(array $manifest): bool {
        $safety = $manifest['safety'] ?? null;
        return is_array($safety)
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true
            && count($safety) === 3;
    }

    private function repositoryRoot(): ?string {
        $directory = __DIR__;
        while ($directory !== dirname($directory)) {
            if (is_file($directory.'/'.self::ROOT_RELATIVE)) {
                return $directory;
            }
            $directory = dirname($directory);
        }
        return null;
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        if ($repositoryRoot === null) {
            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'status' => 'INCOMPLETE',
                'layer' => 'backend',
                'component' => self::COMPONENT,
                'implementation_operations_enabled' => false,
                'reason' => 'repository_root_not_found',
            ];
        }

        $rootPath = $repositoryRoot.'/'.self::ROOT_RELATIVE;
        $backendPath = $repositoryRoot.'/'.self::BACKEND_RELATIVE;
        $infrastructurePath = $repositoryRoot.'/'.self::INFRASTRUCTURE_RELATIVE;
        $root = $this->readManifest($rootPath);
        $backend = $this->readManifest($backendPath);
        $infrastructure = $this->readManifest($infrastructurePath);

        $rootValid = ($root['module_id'] ?? null) === self::COMPONENT
            && ($root['layer'] ?? null) === 'global_foundation'
            && ($root['scope'] ?? null) === 'global'
            && ($root['counterpart'] ?? null) === self::INFRASTRUCTURE_RELATIVE
            && !empty($root['responsibilities'])
            && !empty($root['ownership_rules'])
            && $this->validSafety($root);

        $backendValid = ($backend['module_id'] ?? null) === self::COMPONENT
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($backend['root_contract'] ?? null) === self::ROOT_RELATIVE
            && !empty($backend['responsibilities'])
            && !empty($backend['ownership_rules'])
            && $this->validSafety($backend);

        $infrastructureValid = ($infrastructure['module_id'] ?? null) === self::COMPONENT
            && ($infrastructure['layer'] ?? null) === 'global_infrastructure'
            && ($infrastructure['scope'] ?? null) === 'global'
            && ($infrastructure['counterpart'] ?? null) === self::ROOT_RELATIVE
            && !empty($infrastructure['responsibilities'])
            && !empty($infrastructure['ownership_rules'])
            && $this->validSafety($infrastructure);

        $valid = $rootValid && $backendValid && $infrastructureValid;

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer' => 'backend',
            'component' => self::COMPONENT,
            'root_manifest_valid' => $rootValid,
            'backend_manifest_valid' => $backendValid,
            'infrastructure_manifest_valid' => $infrastructureValid,
            'implementation_operations_enabled' => false,
            'implementation_status' => 'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract' => $rootPath,
        ];
    }
}
