<?php
/** Backend Identity Global Foundation Ecosystem manager. */
final class BackendIdentityGlobalFoundationEcosystemManager {
    public const NAME = 'BACKEND IDENTITY GLOBAL FOUNDATION ECOSYSTEM';
    public const VERSION = '1.2.0';
    private const COMPONENT = 'identity';
    private const ROOT_CONTRACT = 'foundation/global_ecosystem/global_foundation_ecosystem/identity/module.json';
    private const BACKEND_CONTRACT = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/identity/module.json';
    private const INFRASTRUCTURE_CONTRACT = 'infrastructure/global_ecosystem/global_infrastructure_ecosystem/identity/module.json';

    private const EXPECTED_SAFETY = [
        'secrets_in_repository' => false,
        'privileged_operations_require_authorization' => true,
        'destructive_operations_require_explicit_approval' => true,
    ];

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
        $raw = file_get_contents($path);
        if ($raw === false) {
            return [];
        }
        $data = json_decode($raw, true);
        return is_array($data) ? $data : [];
    }

    private function validCommon(array $data): bool {
        return ($data['module_id'] ?? null) === self::COMPONENT
            && isset($data['responsibilities']) && is_array($data['responsibilities']) && count($data['responsibilities']) > 0
            && isset($data['ownership_rules']) && is_array($data['ownership_rules']) && count($data['ownership_rules']) > 0
            && ($data['safety'] ?? null) === self::EXPECTED_SAFETY;
    }

    public function status(): array {
        $repositoryRoot = $this->repositoryRoot();
        if ($repositoryRoot === null) {
            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'status' => 'INCOMPLETE',
                'component' => self::COMPONENT,
                'repository_root_found' => false,
                'implementation_operations_enabled' => false,
                'reason' => 'repository_root_not_found',
            ];
        }

        $backend = $this->readManifest($repositoryRoot.'/'.self::BACKEND_CONTRACT);
        $foundation = $this->readManifest($repositoryRoot.'/'.self::ROOT_CONTRACT);
        $infrastructure = $this->readManifest($repositoryRoot.'/'.self::INFRASTRUCTURE_CONTRACT);

        $backendValid = $this->validCommon($backend)
            && ($backend['layer'] ?? null) === 'backend_foundation'
            && ($backend['scope'] ?? null) === 'backend'
            && ($backend['root_contract'] ?? null) === self::ROOT_CONTRACT;
        $foundationValid = $this->validCommon($foundation)
            && ($foundation['layer'] ?? null) === 'global_foundation'
            && ($foundation['scope'] ?? null) === 'global'
            && ($foundation['counterpart'] ?? null) === self::INFRASTRUCTURE_CONTRACT;
        $infrastructureValid = $this->validCommon($infrastructure)
            && ($infrastructure['layer'] ?? null) === 'global_infrastructure'
            && ($infrastructure['scope'] ?? null) === 'global'
            && ($infrastructure['counterpart'] ?? null) === self::ROOT_CONTRACT;
        $valid = $backendValid && $foundationValid && $infrastructureValid;

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'status' => $valid ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'layer' => 'backend',
            'component' => self::COMPONENT,
            'repository_root_found' => true,
            'backend_manifest_valid' => $backendValid,
            'root_contract_valid' => $foundationValid,
            'infrastructure_counterpart_valid' => $infrastructureValid,
            'implementation_operations_enabled' => false,
            'implementation_status' => 'CONTRACT_AND_INTEGRATION_SCAFFOLD',
            'root_contract' => $repositoryRoot.'/'.self::ROOT_CONTRACT,
        ];
    }
}
