<?php
declare(strict_types=1);
/** Backend RESYNC global ecosystem contract validator. */
final class GlobalResyncEcosystemManager {
    public const NAME = 'BACKEND RESYNC GLOBAL ECOSYSTEM';
    public const VERSION = '1.1.0';

    private function validateManifest(string $path, string $layer, string $scope, bool $requireRootContract = false): array {
        if (!is_file($path) || !is_readable($path)) {
            return ['valid' => false, 'path' => $path];
        }
        $data = json_decode((string) file_get_contents($path), true);
        if (!is_array($data)) {
            return ['valid' => false, 'path' => $path];
        }
        $safety = $data['safety'] ?? [];
        $valid = ($data['module_id'] ?? null) === 'resync'
            && ($data['layer'] ?? null) === $layer
            && ($data['scope'] ?? null) === $scope
            && is_array($data['responsibilities'] ?? null) && count($data['responsibilities']) > 0
            && is_array($data['ownership_rules'] ?? null) && count($data['ownership_rules']) > 0
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
        if ($requireRootContract) {
            $valid = $valid && ($data['root_contract'] ?? null) === 'foundation/global_ecosystem/global_foundation_ecosystem/resync/module.json';
        }
        return ['valid' => $valid, 'module_version' => $data['module_version'] ?? null, 'path' => $path];
    }

    public function health(): array {
        $repoRoot = dirname(__DIR__, 7);
        $backendPath = $repoRoot . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/resync/module.json';
        $rootPath = $repoRoot . '/foundation/global_ecosystem/global_foundation_ecosystem/resync/module.json';
        $backend = $this->validateManifest($backendPath, 'backend_foundation', 'backend', true);
        $root = $this->validateManifest($rootPath, 'global_foundation', 'global');
        $valid = $backend['valid'] && $root['valid'];
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'component_key' => 'resync',
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'backend_manifest_valid' => $backend['valid'],
            'root_manifest_valid' => $root['valid'],
            'implementation_ready' => false,
            'provider_operations_enabled' => false,
            'healthy' => $valid
        ];
    }
}
