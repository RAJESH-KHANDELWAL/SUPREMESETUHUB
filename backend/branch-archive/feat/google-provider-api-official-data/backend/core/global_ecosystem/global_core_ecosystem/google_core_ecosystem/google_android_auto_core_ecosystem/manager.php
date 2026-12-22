<?php
declare(strict_types=1);

/** Metadata-only Core manager for Android Auto. */
final class GoogleAndroidAutoCoreManager
{
    public const PRODUCT_NAME = "Android Auto";
    public const PRODUCT_ID = "android_auto";
    public const PACKAGE_ID = "GOOGLE-GOOGLE-ANDROID-AUTO-CORE-ECOSYSTEM";

    public static function manifest(): array
    {
        $raw = file_get_contents(__DIR__ . '/product_manifest.json');
        if ($raw === false) { throw new RuntimeException('Cannot read product_manifest.json'); }
        return json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    }

    public static function status(): array
    {
        $data = self::manifest();
        return [
            'provider' => 'Google',
            'product' => self::PRODUCT_NAME,
            'product_id' => self::PRODUCT_ID,
            'package_id' => self::PACKAGE_ID,
            'layer' => 'CORE',
            'profile_status' => $data['verification']['product_profile'],
            'directory_membership' => $data['official_source']['membership'],
            'live_connection_verified' => false,
        ];
    }
}
