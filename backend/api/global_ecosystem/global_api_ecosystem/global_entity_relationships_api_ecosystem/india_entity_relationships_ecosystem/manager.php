<?php
declare(strict_types=1);

/** Metadata-only manager for India Entity Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'india_entity_relationships',
            'ecosystem_id' => 'INDIA-ENTITY-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
