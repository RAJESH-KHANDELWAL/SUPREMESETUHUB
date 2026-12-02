<?php
declare(strict_types=1);

/** Metadata-only manager for Relationship Verification Provenance. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'relationship_verification_provenance',
            'ecosystem_id' => 'RELATIONSHIP-VERIFICATION-PROVENANCE-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
