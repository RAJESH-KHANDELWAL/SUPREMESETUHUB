<?php
/** Product-level Google Core manager; catalog metadata only. */
final class GoogleProductCoreManager
{
    public static function getProduct(): array { return ['provider' => 'google', 'product_id' => 'google_maps_time_zone', 'product_name' => 'Google Maps Time Zone', 'category' => 'MAPS_AND_GEOSPATIAL', 'core_folder' => 'google_maps_time_zone_core_ecosystem', 'api_folder' => 'google_maps_time_zone_api_ecosystem', 'registration_status' => 'CATALOG_REGISTERED', 'live_connection_verified' => false]; }
    public static function status(): array { return ['success' => true] + self::getProduct(); }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::getProduct()['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }
}
