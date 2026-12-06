<?php
/** Product-level Google AdMob Core manager; catalog metadata only. */
final class GoogleAdMobCoreManager
{
    public static function getProduct(): array
    {
        return [
            'provider' => 'google',
            'product_id' => 'google_admob',
            'product_name' => 'Google AdMob',
            'category' => 'MOBILE_ADVERTISING',
            'core_folder' => 'google_admob_core_ecosystem',
            'api_folder' => 'google_admob_api_ecosystem',
            'registration_status' => 'CATALOG_REGISTERED',
            'live_connection_verified' => false,
        ];
    }

    public static function status(): array
    {
        return ['success' => true] + self::getProduct();
    }

    public static function capabilities(): array
    {
        return [
            'success' => true,
            'product_id' => self::getProduct()['product_id'],
            'declared' => [],
            'note' => 'Catalog registration does not imply executable capabilities.',
        ];
    }
}
