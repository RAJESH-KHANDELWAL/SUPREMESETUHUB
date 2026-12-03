<?php
/** Metadata-only interoperability facade for LINODE OBJECT STORAGE hosting API. */
final class HostingProviderApiMetadata
{
    public const PROVIDER_ID = 'global_linode_object_storage';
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
