<?php
/** Product-level Google Core manager; metadata only, no live provider calls. */
final class GoogleProductCoreManager
{
    public const PRODUCT = {
    'provider' => "google",
    'product_id' => "google_apps_script",
    'product_name' => "Google Apps Script",
    'category' => "AUTOMATION_AND_DEVELOPER_TOOLS",
    'core_folder' => "google_apps_script_core_ecosystem",
    'api_folder' => "google_apps_script_api_ecosystem",
    'registration_status' => "CATALOG_REGISTERED",
    'live_connection_verified' => false
};
    public static function getProduct(): array { return self::PRODUCT; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::PRODUCT['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
