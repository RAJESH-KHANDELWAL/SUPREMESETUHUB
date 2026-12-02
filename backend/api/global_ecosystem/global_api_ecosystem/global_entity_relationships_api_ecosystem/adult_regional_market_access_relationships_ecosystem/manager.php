<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Regional Market Access Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_regional_market_access_relationships',
            'ecosystem_id' => 'ADULT-REGIONAL-MARKET-ACCESS-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
