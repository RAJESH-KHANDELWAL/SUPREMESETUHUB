<?php
/** Product-level Google Core manager; catalog metadata only. */
final class GoogleProductCoreManager
{
    public static function getProduct(): array { return ['provider' => 'google', 'product_id' => 'google_street_view', 'product_name' => 'Street View', 'category' => 'MAPS_AND_IMAGERY', 'core_folder' => 'google_street_view_core_ecosystem', 'api_folder' => 'google_street_view_api_ecosystem', 'registration_status' => 'CATALOG_REGISTERED', 'live_connection_verified' => false]; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::getProduct()['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
