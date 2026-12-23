<?php
declare(strict_types=1);
require_once dirname(__DIR__, 3) . '/backend/dashboard/global_ecosystem/global_dashboard_ecosystem/manager.php';
$manager = new GlobalDashboardEcosystemManager();
$catalog = $manager->metadata();
if (($catalog['ecosystem_id'] ?? null) !== 'global.dashboard') {
    throw new RuntimeException('Repository Global Dashboard PHP test failed.');
}
echo "Repository Global Dashboard Ecosystem PHP test passed.\\n";
