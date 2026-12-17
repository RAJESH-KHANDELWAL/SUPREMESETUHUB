<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\API\OfficialGlobalInventory;

final class Manager
{
    public static function status(): array
    {
        return [
            'success' => true,
            'owner' => 'API_ADAPTER',
            'canonical_owner' => 'CORE',
            'inventory_status' => 'READ_ONLY_ADAPTER_CONTRACT',
            'http_endpoint_enabled' => false,
            'authentication_enabled' => false,
            'core_manager' => 'GlobalEntityRelationships\\CORE\\OfficialGlobalInventory\\Manager',
        ];
    }
}
