<?php
declare(strict_types=1);

/** Metadata-only manager for Trust Safety Moderation Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'trust_safety_moderation_relationships',
            'ecosystem_id' => 'TRUST-SAFETY-MODERATION-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
