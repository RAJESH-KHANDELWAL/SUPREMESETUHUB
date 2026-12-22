<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Research & Science relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'research_science',
            'domain_name' => 'Research & Science',
            'ecosystem_type' => 'API',
            'entity_types' => ["researcher", "institution", "project", "dataset", "publication"],
            'relationship_types' => ["conducts", "funds", "cites", "collaborates_with"],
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
