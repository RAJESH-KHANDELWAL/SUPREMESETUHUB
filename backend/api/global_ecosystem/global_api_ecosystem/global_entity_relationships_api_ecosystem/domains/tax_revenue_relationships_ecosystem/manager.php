<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Tax & Revenue relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'tax_revenue',
            'domain_name' => 'Tax & Revenue',
            'ecosystem_type' => 'API',
            'entity_types' => ["taxpayer", "tax_authority", "return", "assessment"],
            'relationship_types' => ["files_with", "assessed_by", "liable_for", "pays_tax_to"],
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
