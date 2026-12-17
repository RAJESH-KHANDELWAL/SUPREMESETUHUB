<?php
declare(strict_types=1);

/** Read-only CORE domain taxonomy manager for Security & Defence relationships. */
final class DomainRelationshipCoreManager
{
    public static function catalog(): array
    {
        return [
            'domain_key' => 'security_defence',
            'domain_name' => 'Security & Defence',
            'ecosystem_type' => 'CORE',
            'entity_types' => ["agency", "unit", "person", "facility", "incident"],
            'relationship_types' => ["protects", "commands", "monitors", "responds_to"],
            'governance_controls' => ['source_provenance', 'jurisdiction_scope', 'effective_dates', 'verification_state', 'audit_trail', 'privacy_minimization'],
            'write_operations_enabled' => false,
            'live_external_integration_verified' => false,
            'classification' => 'PROJECT_TAXONOMY_WITH_INTEROPERABILITY_MAPPINGS_PENDING',
        ];
    }
    public static function status(): array
    {
        $data = self::catalog();
        return ['success' => true, 'domain_key' => $data['domain_key'], 'domain_name' => $data['domain_name'], 'entity_type_count' => count($data['entity_types']), 'relationship_type_count' => count($data['relationship_types']), 'write_operations_enabled' => false, 'live_external_integration_verified' => false];
    }
}
