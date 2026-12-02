<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Legal Compliance Regional Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_legal_compliance_regional_relationships',
            'ecosystem_id' => 'ADULT-LEGAL-COMPLIANCE-REGIONAL-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
