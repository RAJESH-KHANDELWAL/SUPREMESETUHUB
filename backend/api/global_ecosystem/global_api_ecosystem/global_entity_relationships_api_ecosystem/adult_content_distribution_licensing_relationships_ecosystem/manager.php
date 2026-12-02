<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Content Distribution Licensing Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_content_distribution_licensing_relationships',
            'ecosystem_id' => 'ADULT-CONTENT-DISTRIBUTION-LICENSING-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
