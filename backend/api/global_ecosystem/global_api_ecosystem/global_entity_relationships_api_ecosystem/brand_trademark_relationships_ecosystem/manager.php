<?php
declare(strict_types=1);

/** Metadata-only manager for Brand Trademark Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'brand_trademark_relationships',
            'ecosystem_id' => 'BRAND-TRADEMARK-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
