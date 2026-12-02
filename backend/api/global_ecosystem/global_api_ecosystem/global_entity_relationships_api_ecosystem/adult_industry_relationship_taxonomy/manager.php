<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Industry Relationship Taxonomy. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_industry_relationship_taxonomy',
            'ecosystem_id' => 'ADULT-INDUSTRY-RELATIONSHIP-TAXONOMY-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
