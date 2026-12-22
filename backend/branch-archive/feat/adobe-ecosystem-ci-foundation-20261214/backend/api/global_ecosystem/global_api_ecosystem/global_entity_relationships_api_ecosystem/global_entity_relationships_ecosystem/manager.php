<?php
declare(strict_types=1);

/** Read-only API taxonomy data manager: Global Entity. */
final class EntityRelationshipCategoryAPIManager
{
    private const DATA = ["category_key" => "global_entity_relationships_ecosystem", "category_name" => "Global Entity", "ecosystem_type" => "API", "entity_types" => ["person", "organization", "government", "asset", "digital_entity", "place", "legal_entity"], "relationship_types" => ["related_to", "owns", "controls", "employs", "regulates", "located_in", "derived_from"], "required_attributes" => ["source_entity_id", "target_entity_id", "relationship_type", "valid_from", "valid_to", "evidence_ref"], "inverse_relationships" => [["predicate" => "related_to", "inverse" => "inverse_of_related_to"], ["predicate" => "owns", "inverse" => "inverse_of_owns"], ["predicate" => "controls", "inverse" => "inverse_of_controls"], ["predicate" => "employs", "inverse" => "inverse_of_employs"], ["predicate" => "regulates", "inverse" => "inverse_of_regulates"], ["predicate" => "located_in", "inverse" => "inverse_of_located_in"], ["predicate" => "derived_from", "inverse" => "inverse_of_derived_from"]], "lifecycle_states" => ["PROPOSED", "ACTIVE", "SUSPENDED", "EXPIRED", "REVOKED", "ARCHIVED"], "verification_states" => ["UNVERIFIED", "PENDING_REVIEW", "VERIFIED", "REJECTED", "EXPIRED"], "governance_controls" => ["source_provenance_required", "jurisdiction_scoped", "effective_dates_supported", "privacy_minimization", "role_based_access", "audit_trail"], "source_basis" => [["id" => "SCHEMA_ORG", "name" => "Schema.org", "url" => "https://schema.org/docs/schemas.html", "status" => "OFFICIAL_VOCABULARY"], ["id" => "W3C_PROV_O", "name" => "W3C PROV-O", "url" => "https://www.w3.org/TR/prov-o/", "status" => "W3C_RECOMMENDATION"], ["id" => "W3C_ORG", "name" => "W3C Organization Ontology", "url" => "https://www.w3.org/TR/vocab-org/", "status" => "W3C_RECOMMENDATION"]], "classification" => "MIXED_OFFICIAL_STANDARDS_AND_PROJECT_TAXONOMY", "data_scope" => "taxonomy_definitions_not_real_world_identity_claims", "safety_boundary" => "Adult-industry categories apply only to consenting adults; exclude minors, coercion, trafficking, non-consensual imagery and sexual violence.", "api_operations" => ["list_category", "get_category_catalog", "list_entity_types", "list_relationship_types", "validate_relationship_payload"]];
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
