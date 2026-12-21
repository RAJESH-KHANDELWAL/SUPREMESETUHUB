<?php
declare(strict_types=1);

require_once dirname(__DIR__, 6) . '/dashboard/global_ecosystem/global_dashboard_ecosystem/manager.php';
$manager = new GlobalDashboardEcosystemManager();
$catalog = $manager->metadata();
$required = ['dashboard_registry', 'layouts', 'pages', 'templates', 'widgets', 'charts', 'tables', 'kpi_views', 'data_source_references'];
foreach ($required as $capability) {
    if (!in_array($capability, $catalog['capabilities'] ?? [], true)) {
        throw new RuntimeException("Missing dashboard capability: {$capability}");
    }
}
echo "Backend Global Dashboard Ecosystem PHP tests passed.\\n";
