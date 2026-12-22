<?php
/** Backend Infrastructure structural health manager. */
final class BackendInfrastructureManager {
    public const NAME = 'BACKEND INFRASTRUCTURE';
    public const VERSION = '1.2.1';
    private const DOMAINS = ['backup','billing','content_delivery_network','containers','database','domain_name_system','domains','email','file_transfer_protocol','firewall','hosting','ip_address_management','load_balancer','model','monitoring','network','object_storage','security','server','transport_layer_security','storage'];
    public function health(): array {
        $root = __DIR__;
        $ecosystem = $root . '/global_ecosystem/global_infrastructure_ecosystem';
        $modules = $ecosystem . '/modules';
        $required = ['__init__.py','controller.py','repository.py','service.py','hostinger_catalog.py'];
        $checks = [];
        foreach ($required as $name) { $checks['canonical_module_' . $name] = is_file($modules . '/' . $name); }
        $checks['root_compatibility_package'] = is_file($root . '/__init__.py');
        $checks['global_ecosystem_entry_manager'] = is_file($root . '/global_ecosystem/manager.py');
        $checks['global_ecosystem_manager'] = is_file($ecosystem . '/manager.py');
        $checks['global_ecosystem_manager_php'] = is_file($ecosystem . '/manager.php');
        $backendGlobal = dirname($root) . '/global_ecosystem';
        $checks['backend_global_hostinger_api'] = is_file($backendGlobal . '/global_hosting_ecosystem/hostinger_api.py');
        $checks['backend_global_nsfwinfra'] = is_file($backendGlobal . '/nsfwinfra_ecosystem/nsfwinfra.py');
        $domainChecks = [];
        foreach (self::DOMAINS as $domain) {
            $domainRoot = $ecosystem . '/' . $domain;
            $domainChecks[$domain] = is_dir($domainRoot) && is_file($domainRoot . '/__init__.py')
                && is_file($domainRoot . '/global_ecosystem/__init__.py');
            $checks['domain_' . $domain] = $domainChecks[$domain];
            $package = $domainRoot . '/global_ecosystem/global_' . $domain . '_ecosystem';
            $checks['domain_package_' . $domain] = is_dir($package) && is_file($package . '/__init__.py');
        }
        $healthy = !in_array(false, $checks, true);
        return [
            'name'=>self::NAME, 'version'=>self::VERSION,
            'status'=>$healthy?'READY':'INCOMPLETE',
            'expected_domain_count'=>count(self::DOMAINS),
            'present_domain_count'=>count(array_filter($domainChecks)),
            'domain_checks'=>$domainChecks, 'checks'=>$checks,
            'healthy'=>$healthy, 'provider_operations_enabled'=>false
        ];
    }
}
