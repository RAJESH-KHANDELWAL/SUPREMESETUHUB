<?php
declare(strict_types=1);

/**
 * PHP metadata/contract facade for the Bada Business CORE links module.
 * Canonical link records are served by the Python CORE service.
 */
final class BadaBusinessLinksCoreManager
{
    public static function getModule(): array
    {
        return [
            'provider' => 'bada_business',
            'module' => 'bada_business_core_links',
            'core_folder' => 'bada_business_core_ecosystem/links',
            'service' => 'BadaBusinessLinksCoreService',
            'mode' => 'READ_ONLY',
            'live_connection_verified' => false,
        ];
    }

    public static function status(): array
    {
        return ['success' => true, 'module' => self::getModule()];
    }
}
