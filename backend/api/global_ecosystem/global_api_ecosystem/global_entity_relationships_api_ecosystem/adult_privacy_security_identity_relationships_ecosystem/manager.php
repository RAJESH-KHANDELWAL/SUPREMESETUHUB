<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Privacy Security Identity Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_privacy_security_identity_relationships',
            'ecosystem_id' => 'ADULT-PRIVACY-SECURITY-IDENTITY-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
