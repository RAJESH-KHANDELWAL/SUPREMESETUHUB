<?php
/** Metadata-only interoperability facade for ZOHO MAIL hosting API. */
final class HostingProviderApiMetadata
{
    public const PROVIDER_ID = 'global_zoho_mail';
    public const INTEGRATION_STATUS = 'CATALOG_ONLY';
    public static function metadata(): array
    {
        return [
            'provider_id' => self::PROVIDER_ID,
            'integration_status' => self::INTEGRATION_STATUS,
            'live_connection_verified' => false,
        ];
    }
}
