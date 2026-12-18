<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Energy & Utilities relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'energy_utilities',
            'domain_name' => 'Energy & Utilities',
            'ecosystem_type' => 'API',
            'entity_types' => ["producer", "grid_operator", "utility", "consumer", "asset"],
            'relationship_types' => ["generates_for", "supplies_to", "connected_to", "meters_for"],
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
            'classification' => 'PROJECT_TAXONOMY_WITH_INTEROPERABILITY_MAPPINGS_PENDING',
        ];
    }
    public static function status(): array
    {
        $data = self::catalog();
        return ['success' => true, 'domain_key' => $data['domain_key'], 'domain_name' => $data['domain_name'], 'entity_type_count' => count($data['entity_types']), 'relationship_type_count' => count($data['relationship_types']), 'write_api_enabled' => false, 'live_external_integration_verified' => false];
    }
}
