<?php
declare(strict_types=1);
/** Customer Service Management Core metadata facade; no API transport or live connection. */
final class AtlassianCustomerServiceManagementCoreManager {
 public static function product(): array { return ['provider'=>'atlassian','product_id'=>'customer_service_management','product_name'=>'Customer Service Management','layer'=>'CORE','core_path'=>'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_customer_service_management_core_ecosystem','live_connection_verified'=>false]; }
}
