<?php
declare(strict_types=1);

require_once dirname(__DIR__, 6) . '/dashboard/global_ecosystem/global_dashboard_ecosystem/manager.php';

$manager = new GlobalDashboardEcosystemManager();
$metadata = $manager->metadata();
if (($metadata['ecosystem_id'] ?? null) !== 'global.dashboard') {
    throw new RuntimeException('Global dashboard package identity mismatch.');
}
$valid = $manager->validateDashboard(['dashboard_id' => 'main', 'title' => 'Main Dashboard', 'widgets' => []]);
if (($valid['metadata_validated'] ?? false) !== true || ($valid['widget_count'] ?? -1) !== 0) {
    throw new RuntimeException('Dashboard metadata validation contract failed.');
}
$readiness = $manager->readiness();
if (($readiness['architecture_ready'] ?? false) !== true || ($readiness['runtime_ready'] ?? true) !== false || ($readiness['production_ready'] ?? true) !== false) {
    throw new RuntimeException('Dashboard readiness boundary contract failed.');
}
echo "Backend Dashboard Ecosystem PHP tests passed.\\n";
