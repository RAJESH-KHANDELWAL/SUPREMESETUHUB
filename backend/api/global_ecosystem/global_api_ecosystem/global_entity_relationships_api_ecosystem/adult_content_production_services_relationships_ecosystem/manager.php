<?php
declare(strict_types=1);

/** Metadata-only manager for Adult Content Production Services Relationships. */
final class EntityRelationshipApiCategoryManager
{
    public function status(): array
    {
        return [
            'category_key' => 'adult_content_production_services_relationships',
            'ecosystem_id' => 'ADULT-CONTENT-PRODUCTION-SERVICES-RELATIONSHIPS-API-ECOSYSTEM',
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
        ];
    }
}
