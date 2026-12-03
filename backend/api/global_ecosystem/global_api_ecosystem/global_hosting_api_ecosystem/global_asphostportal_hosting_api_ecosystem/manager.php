<?php
/** Metadata-only interoperability facade for ASPHOSTPORTAL hosting API. */
final class HostingProviderApiMetadata
{
    public const PROVIDER_ID = 'global_asphostportal';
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
