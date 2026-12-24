<?php
/** Frontend-to-backend Infrastructure structure and contract checker. */
final class FrontendInfrastructureToBackendInfrastructureConnector {
    private const DOMAINS = ['backup','billing','containers','content_delivery_network','database','domain_name_system','domains','email','file_transfer_protocol','firewall','hosting','ip_address_management','load_balancer','model','monitoring','network','object_storage','security','server','transport_layer_security','storage'];

    public function connect(): array {
        $frontend = dirname(__DIR__);
        $repository = dirname(dirname($frontend));
        $backend = $repository . '/backend/infrastructure';
        $ecosystem = $backend . '/global_ecosystem/global_infrastructure_ecosystem';
        $frontendFiles = [
            '__init__.py', 'manager.py', 'manager.php',
            'frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.py',
            'frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.php'
        ];
        $frontendChecks = [];
        foreach ($frontendFiles as $file) { $frontendChecks[$file] = is_file($frontend . '/' . $file); }
        $frontendChecks['global_ecosystem'] = is_dir($frontend . '/global_ecosystem');
        $backendChecks = [
            'backend_infrastructure_root' => is_dir($backend),
            'backend_manager_py' => is_file($backend . '/manager.py'),
            'backend_manager_php' => is_file($backend . '/manager.php'),
            'backend_global_ecosystem_manager' => is_file($backend . '/global_ecosystem/manager.py'),
            'backend_global_infrastructure_manager' => is_file($ecosystem . '/manager.py')
        ];
        $domains = [];
        foreach (self::DOMAINS as $domain) { $domains[$domain] = is_dir($ecosystem . '/' . $domain); }
        $frontendHealthy = !in_array(false, $frontendChecks, true);
        $backendHealthy = !in_array(false, $backendChecks, true) && !in_array(false, $domains, true);
        return [
            'name' => 'FRONTEND-TO-BACKEND INFRASTRUCTURE CONNECTOR',
            'frontend' => ['checks' => $frontendChecks, 'healthy' => $frontendHealthy],
            'backend' => ['checks' => $backendChecks, 'domain_checks' => $domains,
                'expected_domain_count' => count(self::DOMAINS),
                'present_domain_count' => count(array_filter($domains)), 'healthy' => $backendHealthy],
            'connected' => $frontendHealthy && $backendHealthy,
            'connection_type' => 'local structure and contract validation; no provider mutations'
        ];
    }
}
