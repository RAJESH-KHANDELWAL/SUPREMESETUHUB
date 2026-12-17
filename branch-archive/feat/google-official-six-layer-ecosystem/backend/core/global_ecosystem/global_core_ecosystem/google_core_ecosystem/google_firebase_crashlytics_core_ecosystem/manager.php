<?php
/** Product-level Google Core manager; catalog metadata only. */
final class GoogleProductCoreManager
{
    public static function getProduct(): array { return ['provider' => 'google', 'product_id' => 'firebase_crashlytics', 'product_name' => 'Firebase Crashlytics', 'category' => 'APP_QUALITY_AND_CRASH_REPORTING', 'core_folder' => 'google_firebase_crashlytics_core_ecosystem', 'api_folder' => 'google_firebase_crashlytics_api_ecosystem', 'registration_status' => 'CATALOG_REGISTERED', 'live_connection_verified' => false]; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::getProduct()['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
