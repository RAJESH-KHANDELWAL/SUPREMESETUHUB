<?php
declare(strict_types=1);

/** Metadata-only manager for Digital Platform Social Media Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'digital_platform_social_media_relationships',
            'ecosystem_id' => 'DIGITAL-PLATFORM-SOCIAL-MEDIA-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
