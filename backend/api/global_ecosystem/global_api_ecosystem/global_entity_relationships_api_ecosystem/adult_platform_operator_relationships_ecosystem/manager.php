<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Platform Operator Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_platform_operator_relationships',
            'ecosystem_id' => 'ADULT-PLATFORM-OPERATOR-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
