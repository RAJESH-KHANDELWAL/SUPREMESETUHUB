<?php
declare(strict_types=1);

/** Metadata-only Core manager for Cars with Google built-in. */
final class GoogleCarsWithGoogleBuiltInCoreManager
{
    public const PRODUCT_NAME = "Cars with Google built-in";
    public const PRODUCT_ID = "cars_with_google_built_in";
    public const PACKAGE_ID = "GOOGLE-CARS-WITH-GOOGLE-BUILT-IN-CORE-ECOSYSTEM";

    public static function manifest(): array
    {
        $raw = file_get_contents(__DIR__ . '/product_manifest.json');
        if ($raw === false) { throw new RuntimeException('Cannot read product_manifest.json'); }
        return json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    }

    public static function status(): array
    {
        $data = self::manifest();
        return ['provider'=>'Google','product'=>self::PRODUCT_NAME,'product_id'=>self::PRODUCT_ID,
                'package_id'=>self::PACKAGE_ID,
                'layer'=>'CORE','profile_status'=>$data['verification']['product_profile'],
                'directory_membership'=>$data['official_source']['membership'],'live_connection_verified'=>false];
    }
}
