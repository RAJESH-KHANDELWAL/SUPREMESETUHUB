<?php
/** Catalog manager for a documented Apple SDK/API family. */
final class AppleSDKFamilyManager
{
    public const NAME = 'APPLE SDK API FAMILY';
    public const STATUS = 'DOCUMENTATION_CATALOG_ONLY';
    public const ECOSYSTEM_ID = 'core_bluetooth';
    public const DISPLAY_NAME = 'Core Bluetooth';
    public const OFFICIAL_DOCS = 'https://developer.apple.com/documentation/corebluetooth';

    public function status(): array
    {
        return ['success' => true, 'ecosystem_id' => self::ECOSYSTEM_ID,
            'name' => self::DISPLAY_NAME, 'status' => self::STATUS,
            'official_docs' => self::OFFICIAL_DOCS,
            'live_connection_verified' => false, 'api_calls_performed' => 0];
    }
}
