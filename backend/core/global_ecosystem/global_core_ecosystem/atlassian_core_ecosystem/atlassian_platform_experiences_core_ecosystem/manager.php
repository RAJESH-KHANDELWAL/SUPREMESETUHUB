<?php
declare(strict_types=1);
/** Atlassian Platform Experiences Core metadata facade; no provider API transport. */
final class AtlassianPlatformExperiencesCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'platform_experiences','product_name'=>'Atlassian Platform Experiences','layer'=>'CORE','platform'=>'CLOUD_PLATFORM','lifecycle_status'=>'ATLAS_BRAND_RETIRED_FEATURES_MIGRATED','migration_complete_date'=>'2025-03-03','capabilities'=>['ATLASSIAN_HOME','GOALS','PROJECTS','TEAMS','TOPICS'],'core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_platform_experiences_core_ecosystem','live_connection_verified'=>false]; }
}
