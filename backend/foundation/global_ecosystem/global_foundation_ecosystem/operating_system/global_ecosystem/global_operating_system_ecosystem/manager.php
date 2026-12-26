<?php
declare(strict_types=1);

/** Contract adapter for the platform-neutral Operating System ecosystem. */
final class GlobalOperatingSystemEcosystemManager
{
    public const NAME = 'GLOBAL OPERATING SYSTEM ECOSYSTEM';
    public const VERSION = '1.1.0';

    private function readManifest(string $path): ?array
    {
        if (!is_file($path)) {
            return null;
        }
        $raw = file_get_contents($path);
        if ($raw === false) {
            return null;
        }
        $data = json_decode($raw, true);
        return is_array($data) ? $data : null;
    }

    private function validSafety(?array $manifest): bool
    {
        if (!is_array($manifest) || !isset($manifest['safety']) || !is_array($manifest['safety'])) {
            return false;
        }
        $safety = $manifest['safety'];
        return ($safety['secrets_in_repository'] ?? null) === false
            && ($safety['privileged_operations_require_authorization'] ?? null) === true
            && ($safety['destructive_operations_require_explicit_approval'] ?? null) === true;
    }

    public function health(): array
    {
        $repositoryRoot = dirname(__DIR__, 7);
        $backendRelative = 'backend/foundation/global_ecosystem/global_foundation_ecosystem/operating_system/module.json';
        $rootRelative = 'foundation/global_ecosystem/global_foundation_ecosystem/operating_system/module.json';
        $backend = $this->readManifest($repositoryRoot . '/' . $backendRelative);
        $root = $this->readManifest($repositoryRoot . '/' . $rootRelative);

        $checks = [
            'backend_manifest_exists_and_valid' => $backend !== null,
            'root_manifest_exists_and_valid' => $root !== null,
            'backend_module_id' => ($backend['module_id'] ?? null) === 'operating_system',
            'backend_layer' => ($backend['layer'] ?? null) === 'backend_foundation',
            'backend_scope' => ($backend['scope'] ?? null) === 'backend',
            'backend_root_contract' => ($backend['root_contract'] ?? null) === $rootRelative,
            'backend_responsibilities' => isset($backend['responsibilities']) && is_array($backend['responsibilities']) && count($backend['responsibilities']) > 0,
            'backend_ownership_rules' => isset($backend['ownership_rules']) && is_array($backend['ownership_rules']) && count($backend['ownership_rules']) > 0,
            'backend_safety' => $this->validSafety($backend),
            'root_module_id' => ($root['module_id'] ?? null) === 'operating_system',
            'root_layer' => ($root['layer'] ?? null) === 'global_foundation',
            'root_scope' => ($root['scope'] ?? null) === 'global',
            'root_responsibilities' => isset($root['responsibilities']) && is_array($root['responsibilities']) && count($root['responsibilities']) > 0,
            'root_ownership_rules' => isset($root['ownership_rules']) && is_array($root['ownership_rules']) && count($root['ownership_rules']) > 0,
            'root_safety' => $this->validSafety($root),
        ];
        $healthy = !in_array(false, $checks, true);

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'component_key' => 'operating_system',
            'status' => $healthy ? 'CONTRACT_VALIDATED' : 'INCOMPLETE',
            'checks' => $checks,
            'platform_neutral' => true,
            'android_specific_implementation_separate' => true,
            'implementation_ready' => false,
            'provider_operations_enabled' => false,
            'healthy' => $healthy,
        ];
    }
}
