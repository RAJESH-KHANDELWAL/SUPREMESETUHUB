<?php
/** Health manager for the REBACKUP metadata orchestration ecosystem. */
final class RebackupEcosystemManager {
    public const NAME = 'GLOBAL REBACKUP ECOSYSTEM';
    public const VERSION = '1.1.0';

    public function health(): array {
        $root = __DIR__;
        $domainRoot = dirname(dirname($root));
        $checks = [];
        foreach (['__init__.py', 'manager.py', 'manager.php'] as $file) {
            $checks['package_file_' . $file] = is_file($root . '/' . $file);
        }
        $checks['parent_global_ecosystem_package'] = is_file(dirname($root) . '/__init__.py');
        $checks['domain_package_initializer'] = is_file($domainRoot . '/__init__.py');
        $checks['metadata_model'] = is_file($domainRoot . '/model.py');
        $checks['metadata_service'] = is_file($domainRoot . '/service.py');
        $checks['metadata_controller'] = is_file($domainRoot . '/controller.py');
        $healthy = !in_array(false, $checks, true);

        return [
            'name' => self::NAME,
            'version' => self::VERSION,
            'ecosystem_id' => 'global-rebackup-ecosystem',
            'status' => $healthy ? 'READY' : 'INCOMPLETE',
            'checks' => $checks,
            'healthy' => $healthy,
            'implementation_status' => 'METADATA_ORCHESTRATION_ONLY',
            'provider_operations_enabled' => false,
            'execution_enabled' => false,
        ];
    }
}
