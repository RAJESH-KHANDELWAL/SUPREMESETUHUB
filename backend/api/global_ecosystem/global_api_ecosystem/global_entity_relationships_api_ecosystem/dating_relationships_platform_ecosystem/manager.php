<?php
declare(strict_types=1);

/** Metadata-only manager for Dating Relationships Platform. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'dating_relationships_platform',
            'ecosystem_id' => 'DATING-RELATIONSHIPS-PLATFORM-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
