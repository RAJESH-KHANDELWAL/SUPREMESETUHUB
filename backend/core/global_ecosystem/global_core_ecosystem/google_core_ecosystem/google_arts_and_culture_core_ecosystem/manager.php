<?php
declare(strict_types=1);

/** Metadata-only Core manager for Google Arts & Culture. */
final class GoogleArtsCultureCoreManager
{
    public const PRODUCT_NAME = "Google Arts & Culture";
    public const PRODUCT_ID = "google_art_and_culture";
    public const PACKAGE_ID = "GOOGLE-ARTS-AND-CULTURE-CORE-ECOSYSTEM";

    public static function getProduct(): array { return ['provider' => 'google', 'product_id' => 'google_art_and_culture', 'product_name' => 'Google Arts & Culture', 'category' => 'ARTS_AND_CULTURE', 'core_folder' => 'google_arts_and_culture_core_ecosystem', 'api_folder' => 'google_art_and_culture_api_ecosystem', 'registration_status' => 'CATALOG_REGISTERED', 'live_connection_verified' => false]; }
    public static function capabilities(): array { return ['success' => true, 'product_id' => self::getProduct()['product_id'], 'declared' => [], 'note' => 'Catalog registration does not imply executable capabilities.']; }

    public static function manifest(): array
    {
        $raw = file_get_contents(__DIR__ . '/product_manifest.json');
        if ($raw === false) { throw new RuntimeException('Cannot read product_manifest.json'); }
        return json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    }

    public static function status(): array
    {
        $data = self::manifest();
        return ['success'=>true,'provider'=>'Google','product'=>self::PRODUCT_NAME,'product_id'=>self::PRODUCT_ID,
                'package_id'=>self::PACKAGE_ID,
                'layer'=>'CORE','profile_status'=>$data['verification']['product_profile'],
                'directory_membership'=>$data['official_source']['membership'],'live_connection_verified'=>false] + self::getProduct();
    }
}
