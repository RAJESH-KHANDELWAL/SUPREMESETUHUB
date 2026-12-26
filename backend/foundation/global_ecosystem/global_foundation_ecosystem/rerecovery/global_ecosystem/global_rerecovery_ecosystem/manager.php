<?php
declare(strict_types=1);

/** Contract validation adapter for Global RERECOVERY Ecosystem. */
final class GlobalRerecoveryEcosystemManager
{
    public const NAME = 'GLOBAL RERECOVERY ECOSYSTEM';
    public const VERSION = '1.1.0';

    private function readManifest(string $path): ?array
    {
        if (!is_file($path)) {
            return null;
        }
        $decoded = json_decode((string) file_get_contents($path), true);
        return is_array($decoded) ? $decoded : null;
    }

    private function validManifest(?array $data, string $layer, string $scope): bool
    {
        if ($data === null || ($data['module_id'] ?? null) !== 'rerecovery'
            || ($data['layer'] ?? null) !== $layer
            || ($data['scope'] ?? null) !== $scope
            || empty($data['responsibilities'])
            || empty($data['ownership_rules'])) {
            return false;
        }

        $safety = $data['safety'] ?? null;
        return is_array($safety)
            && ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
    }

    public function health(): array
    {
        $repoRoot = dirname(__DIR__, 7);
        $backendPath = dirname(__DIR__, 2) . '/module.json';
        $rootPath = $repoRoot . '/foundation/global_ecosystem/global_foundation_ecosystem/rerecovery/module.json';
        $backend = $this->readManifest($backendPath);
        $root = $this->readManifest($rootPath);

        $backendValid = $this->validManifest($backend, 'backend_foundation', 'backend');
        $rootValid = $this->validManifest($root, 'global_foundation', 'global');
        $rootContractValid = $backendValid
            && $rootValid
            && ($backend['root_contract'] ?? null)
                === 'foundation/global_ecosystem/global_foundation_ecosystem/rerecovery/module.json';

        $checks = [
            'backend_manifest_valid' => $backendValid,
            'root_manifest_valid' => $rootValid,
            'root_contract_valid' => $rootContractValid,
        ];
        $healthy = !in_array(false, $checks, true);

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'component_key' => 'rerecovery',
            'status' => $healthy ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'checks' => $checks,
            'implementation_ready' => false,
            'provider_operations_enabled' => false,
            'healthy' => $healthy,
        ];
    }
}
