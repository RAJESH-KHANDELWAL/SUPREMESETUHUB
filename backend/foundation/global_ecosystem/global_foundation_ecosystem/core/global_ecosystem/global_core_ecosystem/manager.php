<?php
/** Backend Core Global Foundation Ecosystem contract manager. */
final class BackendCoreGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND CORE GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.1.0';
    private const COMPONENT = 'core';

    private function repositoryRoot(): ?string {
        $directory = __DIR__;
        while ($directory !== dirname($directory)) {
            if (is_file($directory.'/foundation/global_ecosystem/global_foundation_ecosystem/core/module.json')) {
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

        $backendManifestPath = $repositoryRoot.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/core/module.json';
        $rootManifestPath = $repositoryRoot.'/foundation/global_ecosystem/global_foundation_ecosystem/core/module.json';
        $backend = is_file($backendManifestPath)
            ? json_decode((string) file_get_contents($backendManifestPath), true)
            : null;
        $root = is_file($rootManifestPath)
            ? json_decode((string) file_get_contents($rootManifestPath), true)
            : null;

        $valid = is_array($backend)
            && is_array($root)
            && ($backend['module_id'] ?? null) === self::COMPONENT
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($root['module_id'] ?? null) === self::COMPONENT
            && ($backend['root_contract'] ?? null) === 'foundation/global_ecosystem/global_foundation_ecosystem/core/module.json'
            && !empty($backend['responsibilities'])
            && !empty($backend['ownership_rules'])
            && is_array($backend['safety'] ?? null);

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer' => 'backend',
            'component' => self::COMPONENT,
            'implementation_operations_enabled' => false,
            'implementation_status' => 'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract' => $rootManifestPath,
        ];
    }
}
