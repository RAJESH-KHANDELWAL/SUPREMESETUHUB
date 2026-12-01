<?php
declare(strict_types=1);
/** Assets Core metadata facade; no API transport or live connection. */
final class AtlassianAssetsCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'assets','product_name'=>'Assets','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_assets_core_ecosystem','live_connection_verified'=>false]; }
}
