<?php
/** Repository-wide Foundation structural manager. */
final class RepositoryFoundationManager {
    public const NAME = 'REPOSITORY FOUNDATION';
    public const VERSION = '1.0.0';
    public function health(): array {
        $root = dirname(__DIR__);
        $checks = [
            'foundation_package' => is_file($root.'/foundation/__init__.py'),
            'foundation_manager_py' => is_file($root.'/foundation/manager.py'),
            'foundation_manager_php' => is_file($root.'/foundation/manager.php'),
            'architecture_contract' => is_file($root.'/foundation/architecture_contract.json'),
            'backend_foundation_python' => is_file($root.'/backend/foundation/manager.py'),
            'backend_foundation_php' => is_file($root.'/backend/foundation/manager.php'),
            'frontend_foundation_python' => is_file($root.'/frontend/foundation/manager.py'),
            'frontend_foundation_php' => is_file($root.'/frontend/foundation/manager.php'),
            'repository_ci' => is_dir($root.'/continuous_integration'),
            'repository_workflow' => is_dir($root.'/workflow'),
            'repository_tests' => is_dir($root.'/test'),
        ];
        $data = json_decode((string) @file_get_contents($root.'/foundation/architecture_contract.json'), true);
        $checks['contract_has_three_layers'] = is_array($data) && isset($data['layers']['repository'], $data['layers']['backend'], $data['layers']['frontend']);
        $healthy = !in_array(false, $checks, true);
        return ['name'=>self::NAME, 'version'=>self::VERSION, 'status'=>$healthy?'READY':'INCOMPLETE',
            'checks'=>$checks, 'healthy'=>$healthy, 'contract'=>$data ?: []];
    }
}
