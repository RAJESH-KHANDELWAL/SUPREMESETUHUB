<?php
declare(strict_types=1);

/** Read-only taxonomy manager for Healthcare & Medical relationships. */
final class DomainRelationshipAPIManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'healthcare_medical',
            'domain_name' => 'Healthcare & Medical',
            'ecosystem_type' => 'API',
            'entity_types' => ["patient", "provider", "facility", "practitioner", "care_plan"],
            'relationship_types' => ["treats", "referred_to", "employed_by", "provides_care_to"],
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
