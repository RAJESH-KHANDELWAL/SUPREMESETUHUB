# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities. The 36 category folders classify relationship domains; they do not claim 36 independent provider integrations.

## Official API research catalog

Machine-readable API catalog: `global_entity_relationships_official_api_inventory.json`.

The current research snapshot lists **6 sources with first-party documented API/service interfaces**:
1. GLEIF LEI Data/API — global LEI identity and reported Level 2 parent/child relationships.
2. UK Companies House Public Data API — UK company, officer and persons-with-significant-control records.
3. OpenCorporates REST API — multi-jurisdiction company/officer aggregation with source provenance.
4. U.S. SEC EDGAR Data APIs — filer submissions and XBRL facts; relevant corporate relationship details may need to be extracted from filings.
5. LSEG PermID — entity identifiers, search and matching services.
6. Wikidata Query Service/Wikibase APIs — open, community-maintained knowledge graph.

Open Ownership BODS is listed in the CORE source catalog as a **data standard, not an API provider**; it is therefore not counted among the six APIs.

This is a curated, evidence-backed research snapshot, not a claim that every global jurisdiction or commercial provider has been exhaustively enumerated. The catalog records official documentation, source type, coverage, access and limitations. It does not claim any integration is active.

## Canonical taxonomy

The API taxonomy mirrors the 36 subject categories in GLOBAL ENTITY RELATIONSHIPS CORE. The data/ and tests/ directories are infrastructure, not categories.

## Canonical relationship vocabulary

The registry accepts exactly 21 relationship types: owns, operates, publishes, distributes, parent_of, subsidiary_of, brand_of, founded_by, partner_of, resells, provides_api_to, hosts_content_for, licenses_content_to, age_verifies_for, verifies_consent_for, moderates_for, processes_payments_for, handles_payouts_for, provides_safety_support_to, supplies_technology_to and affiliated_with.

## Record contract

- Required: stable relationship_id, source_entity_id, target_entity_id and canonical relationship_type.
- Optional verification_status: UNVERIFIED (default), PENDING_REVIEW, VERIFIED, REJECTED or EXPIRED.
- Optional source_urls: an array of absolute HTTP(S) evidence URLs.
- Optional metadata: JSON object.
- Relationship IDs must be unique; source and target must be non-empty and different; VERIFIED records require at least one valid HTTP(S) evidence URL.
- JSON Schema: schemas/relationship-record.schema.json.

The registry starts empty. No relationship, ownership, affiliation, consent, licensing, API access or legal status is asserted until evidence is supplied and reviewed.

## Endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=owns

Unknown relationship-type filters return a validation error rather than silently returning an empty result.

## Integration readiness

All six catalog entries currently have `integration_status=NOT_IMPLEMENTED`, `credentials_status=NOT_CONFIGURED` and `live_validation_status=NOT_RUN`. Documentation research must not be confused with a working connector.

## Compliance and safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Store jurisdiction and applicable legal-review status where relevant. Adult-related services must be lawful, age-restricted to adults and consent-based. Exclude minors, non-consensual intimate imagery, exploitation, trafficking and illegal sexual content.

This API catalogs relationship metadata; it does not independently verify claims, host adult content, verify age, process payments or connect external APIs. Those functions require separate authorized integrations and verification.
