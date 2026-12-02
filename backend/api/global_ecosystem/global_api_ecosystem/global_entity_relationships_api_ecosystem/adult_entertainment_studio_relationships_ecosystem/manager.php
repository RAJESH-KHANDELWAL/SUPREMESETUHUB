<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Entertainment Studio Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_entertainment_studio_relationships',
            'ecosystem_id' => 'ADULT-ENTERTAINMENT-STUDIO-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
