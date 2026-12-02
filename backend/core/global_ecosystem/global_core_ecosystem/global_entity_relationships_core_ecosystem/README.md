# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

A read-only CORE control plane for canonical entity references, relationship taxonomy, provenance metadata, verification states and policy validation.

## Canonical taxonomy

The catalog contains 36 subject categories plus one root record. The 36 category folders are the functional taxonomy. The data/ and tests/ directories are infrastructure and are not categories.

The taxonomy spans adult-industry business relationships, creator and agency relationships, platform operations, licensing, distribution, payments, consent, privacy, legal and safety scopes; age verification and consent; dating platforms; sexual-health resources and sexual-wellness education; brands and trademarks; business partners and suppliers; commerce and marketplaces; company ownership and corporate groups; developer/API providers; digital/social platforms; founder/director management; India and global entity references; finance; provenance; trust and safety; and service-tier governance.

## Official-source research catalog

Machine-readable catalog: `global_entity_relationships_official_source_inventory.json`.

The current research snapshot contains **7 source organizations/products**:
- 6 sources with documented API/service interfaces: GLEIF, UK Companies House, OpenCorporates, U.S. SEC EDGAR Data APIs, LSEG PermID and Wikidata.
- 1 technical data standard (not an API provider): Open Ownership BODS.

This is a curated, evidence-backed research snapshot, **not a claim that the global universe of entity-relationship sources is exhausted**. Each entry states its source class, declared coverage, access model, official documentation and limitations. Government registries, aggregators, identifier services, knowledge graphs and data standards are different source classes and must not be presented as interchangeable.

Excluded from the API provider count: India MCA21 (no broadly available public relationship API verified in this pass), Google Knowledge Graph Search API (entity search, not a corporate ownership graph), and vendors whose first-party API docs and relationship fields have not yet been verified.

## Shared relationship vocabulary

21 canonical directed relationship types: owns, operates, publishes, distributes, parent_of, subsidiary_of, brand_of, founded_by, partner_of, resells, provides_api_to, hosts_content_for, licenses_content_to, age_verifies_for, verifies_consent_for, moderates_for, processes_payments_for, handles_payouts_for, provides_safety_support_to, supplies_technology_to and affiliated_with.

## Architecture

- catalog.py: root, 36 canonical categories and relationship vocabulary.
- registry.py: deterministic in-memory taxonomy registry.
- models.py: typed relationship metadata contract.
- policy.py: strict common-field, type, status, self-edge, URL and metadata validation.
- manager.py: status, health, category inventory, tree, dependency map and policy entry point.
- service.py: application-facing read-only facade.
- orchestrator.py: discovery and health coordination.
- Each category folder: category-specific required fields and strict validation contract.
- tests/ and test_global_entity_relationships_core.py: contract and behavior coverage.

## Master catalog alignment

Reference: backend/GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json (GLOBAL_TO_SUPREME_MASTER_ECOSYSTEM), target 2,468 unique entries. This master catalog is referenced only. CORE does not copy, fabricate or mutate its entries.

## Scope and boundary

CORE manages taxonomy and validation only. It does not store relationship records, call provider APIs, authenticate, run background jobs or independently confirm real-world ownership, affiliation, consent, licensing, employment or relationship claims. A supplied source URL and a VERIFIED status are evidence metadata, not independent verification.

## Sensitive relationship domains

Apply data minimization, lawful purpose, access controls, consent where applicable, age-appropriate safeguards and safety review. Do not infer private or sensitive claims from catalog membership. Adult-only service categories must remain lawful, consent-based and restricted to adults.

## Service tiers

Normal, Standard, Advanced, Enterprise and Supreme are classification/governance labels only. They do not imply integrations, access entitlement, verification or service guarantees.
