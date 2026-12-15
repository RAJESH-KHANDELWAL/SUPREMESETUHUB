<?php
declare(strict_types=1);
/** Focus Core metadata facade; no API transport or live connection. */
final class AtlassianFocusCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'focus','product_name'=>'Focus','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_focus_core_ecosystem','live_connection_verified'=>false]; }
}
