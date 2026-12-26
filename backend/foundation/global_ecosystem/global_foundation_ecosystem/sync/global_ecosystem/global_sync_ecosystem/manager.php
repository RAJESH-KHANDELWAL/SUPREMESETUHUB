<?php
declare(strict_types=1);
/** Backend SYNC global ecosystem contract validator. */
final class BackendSyncGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND SYNC GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'sync';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/sync/module.json';

    private function repositoryRoot(): ?string {
        $directory = __DIR__;
        while ($directory !== dirname($directory)) {
            if (is_file($directory . '/' . self::ROOT_CONTRACT)) {
                return $directory;
            }
            $directory = dirname($directory);
        }
        return null;
    }

    private function validateManifest(string $path, string $layer, string $scope, bool $requireRootContract = false): array {
        if (!is_file($path) || !is_readable($path)) {
            return ['valid' => false, 'path' => $path];
        }
        $data = json_decode((string) file_get_contents($path), true);
        if (!is_array($data)) {
            return ['valid' => false, 'path' => $path];
        }
        $safety = $data['safety'] ?? [];
        $valid = ($data['module_id'] ?? null) === self::COMPONENT
            && ($data['layer'] ?? null) === $layer
            && ($data['scope'] ?? null) === $scope
            && is_array($data['responsibilities'] ?? null) && count($data['responsibilities']) > 0
            && is_array($data['ownership_rules'] ?? null) && count($data['ownership_rules']) > 0
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
        if ($requireRootContract) {
            $valid = $valid && ($data['root_contract'] ?? null) === self::ROOT_CONTRACT;
        }
        return ['valid' => $valid, 'module_version' => $data['module_version'] ?? null, 'path' => $path];
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        if ($repositoryRoot === null) {
            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'status' => 'INCOMPLETE',
                'component' => self::COMPONENT,
                'implementation_ready' => false,
                'implementation_operations_enabled' => false,
                'provider_operations_enabled' => false,
                'healthy' => false,
                'reason' => 'repository_root_not_found'
            ];
        }
        $backendPath = $repositoryRoot . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/sync/module.json';
        $rootPath = $repositoryRoot . '/' . self::ROOT_CONTRACT;
        $backend = $this->validateManifest($backendPath, 'backend_foundation', 'backend', true);
        $root = $this->validateManifest($rootPath, 'global_foundation', 'global');
        $valid = $backend['valid'] && $root['valid'];
        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'component' => self::COMPONENT,
            'backend_manifest_valid' => $backend['valid'],
            'root_manifest_valid' => $root['valid'],
            'implementation_ready' => false,
            'implementation_operations_enabled' => false,
            'provider_operations_enabled' => false,
            'healthy' => $valid
        ];
    }
}
