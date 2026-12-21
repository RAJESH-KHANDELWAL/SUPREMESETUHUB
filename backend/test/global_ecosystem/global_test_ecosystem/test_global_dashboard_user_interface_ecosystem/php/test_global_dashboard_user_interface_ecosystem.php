<?php
declare(strict_types=1);
require_once dirname(__DIR__,5).'/user_interface/global_ecosystem/global_user_interface_ecosystem/global_dashboard_user_interface_ecosystem/manager.php';
$manager=new GlobalDashboardUserInterfaceEcosystemManager(); $catalog=$manager->metadata();
foreach(['layout_registry','navigation_metadata','widget_declarations','theme_preferences','responsive_breakpoints'] as $capability) if(!in_array($capability,$catalog['capabilities']??[],true)) throw new RuntimeException("Missing UI capability: {$capability}");
$result=$manager->validateLayout(['layout_id'=>'main','title'=>'Main Dashboard','theme'=>'system','navigation'=>[['label'=>'Overview']],'widgets'=>[['id'=>'summary']]]);
if(($result['metadata_validated']??false)!==true||($result['widget_count']??0)!==1) throw new RuntimeException('UI layout validation failed.');
echo "Global Dashboard User Interface Ecosystem PHP tests passed.\n";
