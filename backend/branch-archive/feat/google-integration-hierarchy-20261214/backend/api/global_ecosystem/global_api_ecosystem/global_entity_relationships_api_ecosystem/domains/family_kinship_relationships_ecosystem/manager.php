<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Family & Kinship relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'family_kinship',
            'domain_name' => 'Family & Kinship',
            'ecosystem_type' => 'API',
            'entity_types' => ["person", "parent", "child", "spouse", "guardian"],
            'relationship_types' => ["parent_of", "child_of", "spouse_of", "sibling_of", "guardian_of"],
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
