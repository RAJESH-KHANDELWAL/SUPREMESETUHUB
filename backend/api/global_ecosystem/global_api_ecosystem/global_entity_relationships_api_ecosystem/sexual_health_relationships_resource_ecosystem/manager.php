<?php
declare(strict_types=1);

/** Metadata-only manager for Sexual Health Relationships Resource. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'sexual_health_relationships_resource',
            'ecosystem_id' => 'SEXUAL-HEALTH-RELATIONSHIPS-RESOURCE-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
