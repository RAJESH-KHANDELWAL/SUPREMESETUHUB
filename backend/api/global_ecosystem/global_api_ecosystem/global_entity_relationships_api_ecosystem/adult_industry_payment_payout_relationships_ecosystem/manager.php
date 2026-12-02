<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Industry Payment Payout Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_industry_payment_payout_relationships',
            'ecosystem_id' => 'ADULT-INDUSTRY-PAYMENT-PAYOUT-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
