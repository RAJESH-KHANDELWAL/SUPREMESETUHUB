<?php
declare(strict_types=1);

/** Metadata-only manager for Founder Director Management Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'founder_director_management_relationships',
            'ecosystem_id' => 'FOUNDER-DIRECTOR-MANAGEMENT-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
