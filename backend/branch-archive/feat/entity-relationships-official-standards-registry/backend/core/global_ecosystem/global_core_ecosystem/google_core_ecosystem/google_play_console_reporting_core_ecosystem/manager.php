<?php
/** Product-level Google Core manager; catalog metadata only. */
final class GoogleProductCoreManager
{
    public static function getProduct(): array { return ['provider' => 'google', 'product_id' => 'google_play_console_reporting', 'product_name' => 'Google Play Console Reporting', 'category' => 'APP_DISTRIBUTION_AND_REPORTING', 'core_folder' => 'google_play_console_reporting_core_ecosystem', 'api_folder' => 'google_play_console_reporting_api_ecosystem', 'registration_status' => 'CATALOG_REGISTERED', 'live_connection_verified' => false]; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::getProduct()['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
