<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Complaints Takedown Dispute Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_complaints_takedown_dispute_relationships',
            'ecosystem_id' => 'ADULT-COMPLAINTS-TAKEDOWN-DISPUTE-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
