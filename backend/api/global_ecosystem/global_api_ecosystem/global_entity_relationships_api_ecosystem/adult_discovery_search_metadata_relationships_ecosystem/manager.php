<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Discovery Search Metadata Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_discovery_search_metadata_relationships',
            'ecosystem_id' => 'ADULT-DISCOVERY-SEARCH-METADATA-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
