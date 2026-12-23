<?php
declare(strict_types=1);
require_once dirname(__DIR__, 3) . '/backend/dashboard/global_ecosystem/global_dashboard_ecosystem/manager.php';
$manager = new GlobalDashboardEcosystemManager();
$result = $manager->validateDashboard(['dashboard_id' => 'repo-check', 'title' => 'Repository Check', 'widgets' => []]);
if (($result['metadata_validated'] ?? false) !== true) {
    throw new RuntimeException('Repository Dashboard PHP test failed.');
}
echo "Repository Dashboard Ecosystem PHP test passed.\\n";
