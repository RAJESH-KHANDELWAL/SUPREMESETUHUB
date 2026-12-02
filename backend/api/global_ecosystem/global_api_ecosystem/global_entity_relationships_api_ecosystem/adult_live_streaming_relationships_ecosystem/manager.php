<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Live Streaming Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_live_streaming_relationships',
            'ecosystem_id' => 'ADULT-LIVE-STREAMING-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
