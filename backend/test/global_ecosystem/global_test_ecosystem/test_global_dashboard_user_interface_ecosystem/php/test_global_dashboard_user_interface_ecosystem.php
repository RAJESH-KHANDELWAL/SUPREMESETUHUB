<?php
declare(strict_types=1);
require_once dirname(__DIR__,5).'/user_interface/global_ecosystem/global_user_interface_ecosystem/global_dashboard_user_interface_ecosystem/manager.php';
$manager=new GlobalDashboardUserInterfaceEcosystemManager();
$catalog=$manager->metadata();
foreach(['api_data_binding','metric_cards','bar_chart_visualization','theme_preferences','responsive_breakpoints','accessibility_metadata'] as $capability) {
    if(!in_array($capability,$catalog['capabilities']??[],true)) throw new RuntimeException("Missing UI capability: {$capability}");
}
if(($catalog['frontend_assets_present']??false)!==true || ($catalog['api_integration_configured']??false)!==true) throw new RuntimeException('Frontend/API implementation metadata is incomplete.');
if(($catalog['frontend_rendering_verified']??true)!==false) throw new RuntimeException('Rendering must not be marked verified before browser testing.');
$result=$manager->validateLayout(['layout_id'=>'main','title'=>'Main Dashboard','theme'=>'system','navigation'=>[['label'=>'Overview']],'widgets'=>[['id'=>'summary']]]);
if(($result['metadata_validated']??false)!==true || ($result['widget_count']??0)!==1) throw new RuntimeException('UI layout validation failed.');
$repoRoot=dirname(__DIR__,6);
foreach(['index.html','app.js'] as $asset) {
    if(!is_file($repoRoot.'/frontend/global-dashboard/'.$asset)) throw new RuntimeException("Missing frontend asset: {$asset}");
}
echo "Global Dashboard User Interface Ecosystem PHP tests passed.\n";
