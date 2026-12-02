<?php
declare(strict_types=1);

/** Metadata-only manager for Age Verification Consent Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'age_verification_consent_relationships',
            'ecosystem_id' => 'AGE-VERIFICATION-CONSENT-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
