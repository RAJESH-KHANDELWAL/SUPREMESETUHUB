<?php
declare(strict_types=1);

/** Metadata-only manager for Developer Api Provider Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'developer_api_provider_relationships',
            'ecosystem_id' => 'DEVELOPER-API-PROVIDER-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
