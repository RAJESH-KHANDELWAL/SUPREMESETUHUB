<?php
declare(strict_types=1);

/** PHP parity facade for aws billing cost and governance core ecosystem AWS Core domain metadata. */
final class AwsBillingCostAndGovernanceCoreEcosystemManager
{
    public static function status(): array
    {
        return [
            'success' => true,
            'provider' => 'aws',
            'ecosystem_id' => 'AWS-BILLING-COST-AND-GOVERNANCE-CORE-ECOSYSTEM',
            'status' => 'CORE_CATALOG_ONLY',
            'enabled' => true,
            'connected' => false,
            'live_connection_verified' => false,
            'aws_api_calls_enabled' => false,
        ];
    }
}
