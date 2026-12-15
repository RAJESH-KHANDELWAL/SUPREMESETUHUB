<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Human & Personal relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'human_person',
            'domain_name' => 'Human & Personal',
            'ecosystem_type' => 'API',
            'entity_types' => ["person", "identity subject", "household member"],
            'relationship_types' => ["employs", "represents", "is_identified_by", "is_authorized_by"],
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
