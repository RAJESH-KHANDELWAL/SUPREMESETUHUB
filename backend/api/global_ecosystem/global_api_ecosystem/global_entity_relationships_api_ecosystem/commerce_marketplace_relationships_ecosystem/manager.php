<?php
declare(strict_types=1);

/** Metadata-only manager for Commerce Marketplace Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'commerce_marketplace_relationships',
            'ecosystem_id' => 'COMMERCE-MARKETPLACE-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
