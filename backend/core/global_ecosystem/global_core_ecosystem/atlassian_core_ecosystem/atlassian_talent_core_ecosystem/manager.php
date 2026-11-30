<?php
declare(strict_types=1);
/** Talent Core metadata facade; no API transport or live connection. */
final class AtlassianTalentCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'talent','product_name'=>'Talent','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_talent_core_ecosystem','live_connection_verified'=>false]; }
}
