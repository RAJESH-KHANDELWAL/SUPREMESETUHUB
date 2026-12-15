<?php
declare(strict_types=1);
/** Fisheye Core metadata facade; no provider API transport. */
final class AtlassianFisheyeCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'fisheye','product_name'=>'Fisheye','layer'=>'CORE','platform'=>'DATA_CENTER','lifecycle_status'=>'END_OF_SALE_END_OF_SUPPORT_SCHEDULED','end_of_sales_date'=>'2025-05-13','end_of_support_date'=>'2028-05-15','migration_targets'=>['BITBUCKET'],'core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_fisheye_core_ecosystem','live_connection_verified'=>false]; }
}
