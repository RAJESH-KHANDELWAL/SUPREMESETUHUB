<?php
/** Backend Storage Global Foundation Ecosystem manager. */
final class BackendStorageGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND STORAGE GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'storage';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/storage/module.json';
    private const BACKEND_MANIFEST = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/storage/module.json';
    private const INFRASTRUCTURE_MANIFEST = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/storage/module.json';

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

    private function readManifest(string $path): array {
        if (!is_file($path) || !is_readable($path)) {
            return [];
        }
        $content = file_get_contents($path);
        if ($content === false) {
            return [];
        }
        $value = json_decode($content, true);
        return is_array($value) ? $value : [];
    }

    private function validSafety(array $manifest): bool {
        $safety = $manifest['safety'] ?? null;
        return is_array($safety)
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        $root = $backend = $infrastructure = [];
        if ($repositoryRoot !== null) {
            $root = $this->readManifest($repositoryRoot.'/'.self::ROOT_CONTRACT);
            $backend = $this->readManifest($repositoryRoot.'/'.self::BACKEND_MANIFEST);
            $infrastructure = $this->readManifest($repositoryRoot.'/'.self::INFRASTRUCTURE_MANIFEST);
        }

        $rootValid = ($root['module_id'] ?? null) === self::COMPONENT
            && ($root['layer'] ?? null) === 'global_foundation'
            && ($root['scope'] ?? null) === 'global'
            && ($root['counterpart'] ?? null) === self::INFRASTRUCTURE_MANIFEST
            && !empty($root['responsibilities'])
            && !empty($root['ownership_rules'])
            && $this->validSafety($root);

        $backendValid = ($backend['module_id'] ?? null) === self::COMPONENT
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT
            && ($backend['counterpart'] ?? null) === self::INFRASTRUCTURE_MANIFEST
            && !empty($backend['responsibilities'])
            && !empty($backend['ownership_rules'])
            && $this->validSafety($backend);

        $infrastructureValid = ($infrastructure['module_id'] ?? null) === self::COMPONENT
            && ($infrastructure['layer'] ?? null) === 'global_infrastructure'
            && ($infrastructure['scope'] ?? null) === 'global'
            && ($infrastructure['counterpart'] ?? null) === self::ROOT_CONTRACT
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
            'root_contract_valid' => $rootValid,
            'backend_manifest_valid' => $backendValid,
            'infrastructure_counterpart_valid' => $infrastructureValid,
            'implementation_operations_enabled' => false,
            'implementation_status' => 'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract' => self::ROOT_CONTRACT,
        ];
    }
}
