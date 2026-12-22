<?php
declare(strict_types=1);

/** PHP parity facade for aws security and identity core ecosystem AWS Core domain metadata. */
final class AwsSecurityAndIdentityCoreEcosystemManager
{
    public static function status(): array
    {
        return [
            'success' => true,
            'provider' => 'aws',
            'ecosystem_id' => 'AWS-SECURITY-AND-IDENTITY-CORE-ECOSYSTEM',
            'status' => 'CORE_CATALOG_ONLY',
            'enabled' => true,
            'connected' => false,
            'live_connection_verified' => false,
            'aws_api_calls_enabled' => false,
        ];
    }
}
