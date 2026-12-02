<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Performer Rights Consent Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_performer_rights_consent_relationships',
            'ecosystem_id' => 'ADULT-PERFORMER-RIGHTS-CONSENT-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
