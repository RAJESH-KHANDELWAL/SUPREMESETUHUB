<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Affiliate Referral Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_affiliate_referral_relationships',
            'ecosystem_id' => 'ADULT-AFFILIATE-REFERRAL-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
