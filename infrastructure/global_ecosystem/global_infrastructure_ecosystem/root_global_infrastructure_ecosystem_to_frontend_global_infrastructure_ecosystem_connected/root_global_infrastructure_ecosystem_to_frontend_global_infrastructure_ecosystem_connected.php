<?php
/** ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED structural connection check. */
final class RootGlobalInfrastructureEcosystemToFrontendGlobalInfrastructureEcosystemConnected {
    public const AREA = 'php';
    public const NAME = 'ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED';
    public const DIRECTION = 'root_to_frontend';

    public static function connect(): array {
        $root = __DIR__;
        while (!is_dir($root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem') && dirname($root) !== $root) {
            $root = dirname($root);
        }
        $checks = [
            'root_global_infrastructure_ecosystem' => is_dir($root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
            'frontend_global_infrastructure_ecosystem' => is_dir($root . '/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
            'root_global_infrastructure_manager_python' => is_file($root . '/infrastructure/manager.py'),
            'root_global_infrastructure_manager_php' => is_file($root . '/infrastructure/manager.php'),
            'frontend_global_infrastructure_manager_python' => is_file($root . '/frontend/infrastructure/global_ecosystem/manager.py'),
            'frontend_global_infrastructure_manager_php' => is_file($root . '/frontend/infrastructure/global_ecosystem/manager.php'),
        ];
        return ['name'=>self::NAME,'area'=>self::AREA,'direction'=>self::DIRECTION,'checks'=>$checks,'connected'=>!in_array(false,$checks,true)];
    }
}
if (PHP_SAPI === 'cli') {
    $report = RootGlobalInfrastructureEcosystemToFrontendGlobalInfrastructureEcosystemConnected::connect();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
    exit($report['connected'] ? 0 : 1);
}
