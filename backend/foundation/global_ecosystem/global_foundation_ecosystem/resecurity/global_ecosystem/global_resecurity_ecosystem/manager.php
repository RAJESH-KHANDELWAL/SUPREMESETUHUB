<?php
/** Backend resecurity global ecosystem contract validator. */
final class BackendResecurityGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND RESECURITY GLOBAL FOUNDATION ECOSYSTEM';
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
        $valid = ($data['module_id'] ?? null) === 'resecurity'
            && ($data['layer'] ?? null) === $layer
            && ($data['scope'] ?? null) === $scope
            && is_array($data['responsibilities'] ?? null) && count($data['responsibilities']) > 0
            && is_array($data['ownership_rules'] ?? null) && count($data['ownership_rules']) > 0
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
        if ($requireRootContract) {
            $valid = $valid && ($data['root_contract'] ?? null) === 'foundation/global_ecosystem/global_foundation_ecosystem/resecurity/module.json';
        }
        return ['valid' => $valid, 'module_version' => $data['module_version'] ?? null, 'path' => $path];
    }

    public function status(): array {
        $repoRoot = dirname(__DIR__, 7);
        $backendManifest = $repoRoot . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/resecurity/module.json';
        $rootManifest = $repoRoot . '/foundation/global_ecosystem/global_foundation_ecosystem/resecurity/module.json';
        $backend = $this->validateManifest($backendManifest, 'backend_foundation', 'backend', true);
        $root = $this->validateManifest($rootManifest, 'global_foundation', 'global');
        $valid = $backend['valid'] && $root['valid'];
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer' => 'backend',
            'component' => 'resecurity',
            'backend_manifest_valid' => $backend['valid'],
            'root_manifest_valid' => $root['valid'],
            'implementation_ready' => false,
            'implementation_operations_enabled' => false,
            'security_service_operations_enabled' => false
        ];
    }
}
