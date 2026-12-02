<?php
declare(strict_types=1);

/** Metadata-only manager for Payments Finance Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'payments_finance_relationships',
            'ecosystem_id' => 'PAYMENTS-FINANCE-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
