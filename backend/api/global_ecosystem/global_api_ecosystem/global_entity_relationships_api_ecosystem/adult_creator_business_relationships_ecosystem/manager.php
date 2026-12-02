<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Creator Business Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_creator_business_relationships',
            'ecosystem_id' => 'ADULT-CREATOR-BUSINESS-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
