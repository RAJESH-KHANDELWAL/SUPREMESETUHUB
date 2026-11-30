<?php
declare(strict_types=1);
/** Crowd Core metadata facade; no provider API transport. */
final class AtlassianCrowdCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'crowd','product_name'=>'Crowd','layer'=>'CORE','platform'=>'DATA_CENTER','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_crowd_core_ecosystem','live_connection_verified'=>false]; }
}
