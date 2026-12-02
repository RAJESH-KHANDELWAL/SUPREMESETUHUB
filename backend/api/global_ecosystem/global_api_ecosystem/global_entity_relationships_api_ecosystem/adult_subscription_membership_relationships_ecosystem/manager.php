<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Subscription Membership Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_subscription_membership_relationships',
            'ecosystem_id' => 'ADULT-SUBSCRIPTION-MEMBERSHIP-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
