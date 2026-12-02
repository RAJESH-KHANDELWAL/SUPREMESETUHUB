<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Content Hosting Cdn Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_content_hosting_cdn_relationships',
            'ecosystem_id' => 'ADULT-CONTENT-HOSTING-CDN-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
