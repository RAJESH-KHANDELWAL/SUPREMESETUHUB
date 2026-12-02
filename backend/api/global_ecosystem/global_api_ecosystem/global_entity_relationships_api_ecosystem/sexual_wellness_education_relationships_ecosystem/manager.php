<?php
declare(strict_types=1);

/** Metadata-only manager for Sexual Wellness Education Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'sexual_wellness_education_relationships',
            'ecosystem_id' => 'SEXUAL-WELLNESS-EDUCATION-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
