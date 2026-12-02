<?php
declare(strict_types=1);

/** Metadata-only manager for Company Ownership Control Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'company_ownership_control_relationships',
            'ecosystem_id' => 'COMPANY-OWNERSHIP-CONTROL-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
