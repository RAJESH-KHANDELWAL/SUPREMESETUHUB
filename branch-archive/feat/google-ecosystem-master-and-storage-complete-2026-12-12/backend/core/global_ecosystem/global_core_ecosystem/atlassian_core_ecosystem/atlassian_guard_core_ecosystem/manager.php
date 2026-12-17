<?php
declare(strict_types=1);
/** Atlassian Guard Core metadata facade; no API transport or live connection. */
final class AtlassianGuardCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'guard','product_name'=>'Atlassian Guard','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_guard_core_ecosystem','live_connection_verified'=>false]; }
}
