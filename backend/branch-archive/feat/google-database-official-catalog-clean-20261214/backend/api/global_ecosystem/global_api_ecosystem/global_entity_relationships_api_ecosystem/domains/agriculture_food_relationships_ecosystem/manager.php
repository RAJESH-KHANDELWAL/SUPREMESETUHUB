<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Agriculture & Food Systems relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'agriculture_food',
            'domain_name' => 'Agriculture & Food Systems',
            'ecosystem_type' => 'API',
            'entity_types' => ["farmer", "producer", "processor", "food_business", "farm"],
            'relationship_types' => ["grows_for", "processes_for", "certifies", "sources_from"],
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
