<?php
declare(strict_types=1);

/** Metadata-only manager for Business Partner Supplier Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'business_partner_supplier_relationships',
            'ecosystem_id' => 'BUSINESS-PARTNER-SUPPLIER-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
