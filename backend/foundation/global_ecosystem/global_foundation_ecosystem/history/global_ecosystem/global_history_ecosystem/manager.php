<?php
declare(strict_types=1);

/** Contract-aware PHP health adapter for Global History Ecosystem. */
final class GlobalHistoryEcosystemManager {
    public const NAME = 'GLOBAL HISTORY ECOSYSTEM';
    public const VERSION = '1.1.0';
    private const MODULE_KEY = 'history';

    private function readManifest(string $path, string $label): array {
        if (!is_file($path)) {
            throw new RuntimeException($label . ' not found: ' . $path);
        }
        $data = json_decode((string) file_get_contents($path), true);
        if (!is_array($data) || json_last_error() !== JSON_ERROR_NONE) {
            throw new RuntimeException($label . ' is not a valid JSON object.');
        }
        return $data;
    }

    public function health(): array {
        try {
            $repositoryRoot = dirname(__DIR__, 7);
            $backendPath = $repositoryRoot . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/history/module.json';
            $rootPath = $repositoryRoot . '/foundation/global_ecosystem/global_foundation_ecosystem/history/module.json';
            $backend = $this->readManifest($backendPath, 'Backend History manifest');
            $root = $this->readManifest($rootPath, 'Root History contract');

            if (($backend['module_id'] ?? null) !== self::MODULE_KEY
                || ($backend['layer'] ?? null) !== 'backend_foundation'
                || ($backend['scope'] ?? null) !== 'backend'
                || ($backend['root_contract'] ?? null) !== 'foundation/global_ecosystem/global_foundation_ecosystem/history/module.json') {
                throw new RuntimeException('Backend History identity, layer, scope or Root contract reference mismatch.');
            }
            if (($root['module_id'] ?? null) !== self::MODULE_KEY
                || ($root['layer'] ?? null) !== 'global_foundation'
                || ($root['scope'] ?? null) !== 'global') {
                throw new RuntimeException('Root History contract identity, layer or scope mismatch.');
            }

            foreach (['responsibilities', 'ownership_rules'] as $key) {
                if (empty($backend[$key]) || !is_array($backend[$key])
                    || empty($root[$key]) || !is_array($root[$key])) {
                    throw new RuntimeException('History contracts require non-empty ' . $key . '.');
                }
            }
            $safety = $backend['safety'] ?? null;
            if (!is_array($safety) || empty($safety)
                || ($safety['privileged_operations_require_authorization'] ?? false) !== true
                || ($safety['destructive_operations_require_explicit_approval'] ?? false) !== true) {
                throw new RuntimeException('Backend History safety requirements are missing or invalid.');
            }

            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'ecosystem' => 'GLOBAL_HISTORY_ECOSYSTEM',
                'component_key' => self::MODULE_KEY,
                'status' => 'CONTRACT_VALIDATED',
                'contract_valid' => true,
                'implementation_ready' => false,
                'provider_operations_enabled' => false,
                'healthy' => true,
            ];
        } catch (Throwable $error) {
            return [
                'name' => self::NAME,
                'version' => self::VERSION,
                'ecosystem' => 'GLOBAL_HISTORY_ECOSYSTEM',
                'component_key' => self::MODULE_KEY,
                'status' => 'INCOMPLETE',
                'contract_valid' => false,
                'implementation_ready' => false,
                'provider_operations_enabled' => false,
                'healthy' => false,
                'error' => $error->getMessage(),
            ];
        }
    }
}
