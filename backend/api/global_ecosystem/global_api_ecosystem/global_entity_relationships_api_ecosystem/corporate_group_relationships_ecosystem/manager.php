<?php
declare(strict_types=1);

/** Metadata-only manager for Corporate Group Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'corporate_group_relationships',
            'ecosystem_id' => 'CORPORATE-GROUP-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
