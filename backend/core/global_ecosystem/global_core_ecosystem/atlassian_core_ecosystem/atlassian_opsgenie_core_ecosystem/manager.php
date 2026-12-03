<?php
declare(strict_types=1);
/** Opsgenie Core metadata facade; no API transport or live connection. */
final class AtlassianOpsgenieCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'opsgenie','product_name'=>'Opsgenie','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_opsgenie_core_ecosystem','live_connection_verified'=>false]; }
}
