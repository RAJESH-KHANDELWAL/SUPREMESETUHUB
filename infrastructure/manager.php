<?php
/** Repository-wide Infrastructure structural manager. */
final class RepositoryInfrastructureManager {
    public const NAME = 'REPOSITORY INFRASTRUCTURE';
    public const VERSION = '1.0.2';
    public function health(): array {
        $root = dirname(__DIR__);
        $ci = $root.'/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture';
        $checks = [
            'repository_foundation_python' => is_file($root.'/foundation/manager.py'),
            'repository_foundation_php' => is_file($root.'/foundation/manager.php'),
            'architecture_contract' => is_file($root.'/foundation/architecture_contract.json'),
            'backend_infrastructure_python' => is_file($root.'/backend/infrastructure/manager.py'),
            'backend_infrastructure_php' => is_file($root.'/backend/infrastructure/manager.php'),
            'frontend_infrastructure_python' => is_file($root.'/frontend/infrastructure/manager.py'),
            'frontend_infrastructure_php' => is_file($root.'/frontend/infrastructure/manager.php'),
            'backend_to_frontend_connector_py' => is_file($root.'/backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py'),
            'backend_to_frontend_connector_php' => is_file($root.'/backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.php'),
            'frontend_to_backend_connector_py' => is_file($root.'/frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py'),
            'frontend_to_backend_connector_php' => is_file($root.'/frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.php'),
            'repository_ci_python' => is_file($ci.'/ci_repository_architecture.py'),
            'repository_ci_php' => is_file($ci.'/ci_repository_architecture.php'),
            'backend_ci_python' => is_file($root.'/backend/continuous_integration/ci_layer_connections.py'),
            'backend_ci_php' => is_file($root.'/backend/continuous_integration/ci_layer_connections.php'),
            'frontend_ci_python' => is_file($root.'/frontend/continuous_integration/ci_layer_connections.py'),
            'frontend_ci_php' => is_file($root.'/frontend/continuous_integration/ci_layer_connections.php'),
            'repository_workflow' => is_file($root.'/.github/workflows/repository-architecture.yml'),
            'repository_workflow_source' => is_file($root.'/workflow/repository-architecture.yml'),
            'backend_workflow' => is_file($root.'/backend/.github/workflows/backend-layer-connections.yml'),
            'backend_workflow_source' => is_file($root.'/backend/workflow/backend-layer-connections.yml'),
            'frontend_workflow' => is_file($root.'/frontend/.github/workflows/frontend-layer-connections.yml'),
            'frontend_workflow_source' => is_file($root.'/frontend/workflow/frontend-layer-connections.yml'),
            'repository_tests' => is_file($root.'/test/test_repository_architecture.py'),
        ];
        $healthy = !in_array(false, $checks, true);
        return ['name'=>self::NAME, 'version'=>self::VERSION,
            'status'=>$healthy?'READY':'INCOMPLETE', 'checks'=>$checks,
            'healthy'=>$healthy, 'provider_operations_enabled'=>false];
    }
}
