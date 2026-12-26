<?php
/** Global Android ecosystem adapter with Root contract validation. */
final class GlobalAndroidEcosystemManager {
    public const NAME = 'GLOBAL ANDROID ECOSYSTEM';
    public const VERSION = '1.1.0';
    private const MODULE_KEY = 'android';

    private function readManifest(string $path, string $label): array {
        if (!is_file($path)) {
            throw new RuntimeException($label . ' not found: ' . $path);
        }
        $decoded = json_decode((string) file_get_contents($path), true);
        if (!is_array($decoded) || json_last_error() !== JSON_ERROR_NONE) {
            throw new RuntimeException($label . ' is not valid JSON.');
        }
        return $decoded;
    }

    public function health(): array {
        try {
            $repositoryRoot = dirname(__DIR__, 7);
            $backendManifestPath = $repositoryRoot . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/android/module.json';
            $rootManifestPath = $repositoryRoot . '/foundation/global_ecosystem/global_foundation_ecosystem/android/module.json';
            $buildFilePath = $repositoryRoot . '/backend/android/global_ecosystem/global_android_ecosystem/native_android_app/app/build.gradle';

            $backend = $this->readManifest($backendManifestPath, 'Backend Android manifest');
            $root = $this->readManifest($rootManifestPath, 'Root Android contract');

            if (($backend['module_id'] ?? null) !== self::MODULE_KEY
                || ($backend['layer'] ?? null) !== 'backend_foundation'
                || ($backend['scope'] ?? null) !== 'backend'
                || ($backend['root_contract'] ?? null) !== 'foundation/global_ecosystem/global_foundation_ecosystem/android/module.json') {
                throw new RuntimeException('Backend Android manifest identity or Root contract reference mismatch.');
            }
            if (($root['module_id'] ?? null) !== self::MODULE_KEY
                || ($root['layer'] ?? null) !== 'global_foundation'
                || ($root['scope'] ?? null) !== 'global') {
                throw new RuntimeException('Root Android contract identity mismatch.');
            }
            foreach (['responsibilities', 'ownership_rules'] as $key) {
                if (empty($backend[$key]) || !is_array($backend[$key])
                    || empty($root[$key]) || !is_array($root[$key])) {
                    throw new RuntimeException('Android contract requires non-empty ' . $key . '.');
                }
            }
            if (empty($backend['safety']) || !is_array($backend['safety'])) {
                throw new RuntimeException('Backend Android manifest requires safety rules.');
            }
            if (!is_file($buildFilePath)) {
                throw new RuntimeException('Android Gradle build file not found: ' . $buildFilePath);
            }

            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'status' => 'CONTRACT_VALIDATED',
                'component_key' => self::MODULE_KEY,
                'contract_valid' => true,
                'project_config_present' => true,
                'build_verified' => false,
                'implementation_ready' => false,
                'provider_operations_enabled' => false,
                'healthy' => true,
            ];
        } catch (Throwable $error) {
            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'status' => 'INCOMPLETE',
                'component_key' => self::MODULE_KEY,
                'contract_valid' => false,
                'project_config_present' => false,
                'build_verified' => false,
                'implementation_ready' => false,
                'provider_operations_enabled' => false,
                'healthy' => false,
                'error' => $error->getMessage(),
            ];
        }
    }
}
