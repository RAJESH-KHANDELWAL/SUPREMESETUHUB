<?php
/** Backend-to-frontend Infrastructure structure and contract checker. */
final class BackendInfrastructureToFrontendInfrastructureConnector {
    private const DOMAINS = ['backup','billing','containers','content_delivery_network','database','domain_name_system','domains','email','file_transfer_protocol','firewall','hosting','ip_address_management','load_balancer','model','monitoring','network','object_storage','security','server','transport_layer_security','storage'];

    public function connect(): array {
        $backend = dirname(__DIR__);
        $repository = dirname(dirname($backend));
        $frontend = $repository . '/frontend/infrastructure';
        $backendEcosystem = $backend . '/global_ecosystem/global_infrastructure_ecosystem';
        $backendFiles = [
            '__init__.py', 'manager.py', 'manager.php',
            'backend_infrastructure_to_frontend_infrastructure_connected/backend_infrastructure_to_frontend_infrastructure_connected.py',
            'backend_infrastructure_to_frontend_infrastructure_connected/backend_infrastructure_to_frontend_infrastructure_connected.php'
        ];
        $backendChecks = [];
        foreach ($backendFiles as $file) { $backendChecks[$file] = is_file($backend . '/' . $file); }
        $backendChecks['global_ecosystem'] = is_dir($backend . '/global_ecosystem');
        $frontendFiles = [
            '__init__.py', 'manager.py', 'manager.php',
            'frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.py',
            'frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.php'
        ];
        $frontendChecks = [];
        foreach ($frontendFiles as $file) { $frontendChecks[$file] = is_file($frontend . '/' . $file); }
        $frontendChecks['global_ecosystem'] = is_dir($frontend . '/global_ecosystem');
        $domains = [];
        foreach (self::DOMAINS as $domain) { $domains[$domain] = is_dir($backendEcosystem . '/' . $domain); }
        $backendHealthy = !in_array(false, $backendChecks, true) && !in_array(false, $domains, true);
        $frontendHealthy = !in_array(false, $frontendChecks, true);
        return [
            'name' => 'BACKEND-TO-FRONTEND INFRASTRUCTURE CONNECTOR',
            'backend' => ['checks' => $backendChecks, 'healthy' => $backendHealthy],
            'frontend' => ['checks' => $frontendChecks, 'healthy' => $frontendHealthy],
            'domain_checks' => $domains,
            'expected_domain_count' => count(self::DOMAINS),
            'present_domain_count' => count(array_filter($domains)),
            'connected' => $backendHealthy && $frontendHealthy,
            'connection_type' => 'local structure and contract validation; no provider mutations'
        ];
    }
}
