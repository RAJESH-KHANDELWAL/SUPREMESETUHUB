<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Creator Agency Management Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_creator_agency_management_relationships',
            'ecosystem_id' => 'ADULT-CREATOR-AGENCY-MANAGEMENT-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
