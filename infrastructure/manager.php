<?php
/** Repository-wide Infrastructure structural manager. */
final class RepositoryInfrastructureManager {
    public const NAME = 'REPOSITORY INFRASTRUCTURE';
    public const VERSION = '1.0.0';
    public function health(): array {
        $root = dirname(__DIR__);
        $checks = [
            'repository_foundation_python' => is_file($root.'/foundation/manager.py'),
            'repository_foundation_php' => is_file($root.'/foundation/manager.php'),
            'architecture_contract' => is_file($root.'/foundation/architecture_contract.json'),
            'backend_infrastructure_python' => is_file($root.'/backend/infrastructure/manager.py'),
            'backend_infrastructure_php' => is_file($root.'/backend/infrastructure/manager.php'),
            'frontend_infrastructure_python' => is_file($root.'/frontend/infrastructure/manager.py'),
            'frontend_infrastructure_php' => is_file($root.'/frontend/infrastructure/manager.php'),
            'backend_to_frontend_connector_py' => is_file($root.'/backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py'),
            'frontend_to_backend_connector_py' => is_file($root.'/frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py'),
            'repository_ci' => is_dir($root.'/continuous_integration'),
            'repository_tests' => is_dir($root.'/test'),
        ];
        $healthy = !in_array(false, $checks, true);
        return ['name'=>self::NAME, 'version'=>self::VERSION, 'status'=>$healthy?'READY':'INCOMPLETE',
            'checks'=>$checks, 'healthy'=>$healthy, 'provider_operations_enabled'=>false];
    }
}
