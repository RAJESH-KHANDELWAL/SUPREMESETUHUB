<?php
declare(strict_types=1);

/** Read-only API taxonomy data manager: Adult Industry Payment Payout. */
final class EntityRelationshipCategoryAPIManager
{
    private const DATA = ["category_key" => "adult_industry_payment_payout_relationships_ecosystem", "category_name" => "Adult Industry Payment Payout", "ecosystem_type" => "API", "entity_types" => ["merchant", "payment_processor", "acquirer", "payout_provider", "payee", "bank"], "relationship_types" => ["processes_payment_for", "settles_funds_to", "pays_out_to", "underwrites_merchant"], "required_attributes" => ["merchant_account_id", "processor_reference", "payout_schedule", "fee_terms", "kyc_status"], "inverse_relationships" => [["predicate" => "processes_payment_for", "inverse" => "inverse_of_processes_payment_for"], ["predicate" => "settles_funds_to", "inverse" => "inverse_of_settles_funds_to"], ["predicate" => "pays_out_to", "inverse" => "inverse_of_pays_out_to"], ["predicate" => "underwrites_merchant", "inverse" => "inverse_of_underwrites_merchant"]], "lifecycle_states" => ["PROPOSED", "ACTIVE", "SUSPENDED", "EXPIRED", "REVOKED", "ARCHIVED"], "verification_states" => ["UNVERIFIED", "PENDING_REVIEW", "VERIFIED", "REJECTED", "EXPIRED"], "governance_controls" => ["source_provenance_required", "jurisdiction_scoped", "effective_dates_supported", "privacy_minimization", "role_based_access", "audit_trail"], "source_basis" => [["id" => "SCHEMA_ORG", "name" => "Schema.org", "url" => "https://schema.org/docs/schemas.html", "status" => "OFFICIAL_VOCABULARY"], ["id" => "W3C_PROV_O", "name" => "W3C PROV-O", "url" => "https://www.w3.org/TR/prov-o/", "status" => "W3C_RECOMMENDATION"], ["id" => "W3C_ORG", "name" => "W3C Organization Ontology", "url" => "https://www.w3.org/TR/vocab-org/", "status" => "W3C_RECOMMENDATION"]], "classification" => "MIXED_OFFICIAL_STANDARDS_AND_PROJECT_TAXONOMY", "data_scope" => "taxonomy_definitions_not_real_world_identity_claims", "safety_boundary" => "Adult-industry categories apply only to consenting adults; exclude minors, coercion, trafficking, non-consensual imagery and sexual violence.", "api_operations" => ["list_category", "get_category_catalog", "list_entity_types", "list_relationship_types", "validate_relationship_payload"]];
    public function catalog(): array { return self::DATA; }
    public function entityTypes(): array { return self::DATA['entity_types']; }
    public function relationshipTypes(): array { return self::DATA['relationship_types']; }
    public function status(): array
    {
        return [
            'success' => true,
            'category_key' => self::DATA['category_key'],
            'category_name' => self::DATA['category_name'],
            'catalog_record_counts' => [
                'entity_types' => count(self::DATA['entity_types']),
                'relationship_types' => count(self::DATA['relationship_types']),
                'required_attributes' => count(self::DATA['required_attributes']),
            ],
            'write_api_enabled' => false,
            'live_external_integration_verified' => false,
            'classification' => self::DATA['classification'],
        ];
    }
}
