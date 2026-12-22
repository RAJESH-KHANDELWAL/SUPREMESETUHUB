<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\CORE\OfficialGlobalInventory;

final class Manager
{
    private const SOURCES = [
        ['id' => 'UNSD-ISIC-REV4', 'name' => 'International Standard Industrial Classification', 'authority' => 'United Nations Statistics Division', 'scope' => 'Economic activity classification', 'domain' => 'activity', 'status' => 'REFERENCE_CURATED', 'url' => 'https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf'],
        ['id' => 'GLEIF-LEI', 'name' => 'Legal Entity Identifier', 'authority' => 'Global Legal Entity Identifier Foundation', 'scope' => 'Identification of legal entities and relationship data', 'domain' => 'legal_entity_identity', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://www.gleif.org/en/lei-data'],
        ['id' => 'ISO-3166', 'name' => 'ISO 3166 country codes', 'authority' => 'International Organization for Standardization', 'scope' => 'Country and subdivision codes', 'domain' => 'geography', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://www.iso.org/iso-3166-country-codes.html'],
        ['id' => 'ISO-4217', 'name' => 'ISO 4217 currency codes', 'authority' => 'International Organization for Standardization', 'scope' => 'Currency identifiers', 'domain' => 'currency', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://www.iso.org/iso-4217-currency-codes.html'],
        ['id' => 'ISO-639', 'name' => 'ISO 639 language codes', 'authority' => 'International Organization for Standardization', 'scope' => 'Language identifiers', 'domain' => 'language', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://www.iso.org/iso-639-language-codes.html'],
        ['id' => 'UN-M49', 'name' => 'UN M49 Standard country or area codes', 'authority' => 'United Nations Statistics Division', 'scope' => 'Geographic regions, countries and areas for statistical use', 'domain' => 'geography', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://unstats.un.org/unsd/methodology/m49/'],
        ['id' => 'W3C-RDF', 'name' => 'Resource Description Framework', 'authority' => 'World Wide Web Consortium', 'scope' => 'Graph-based representation of resources and links', 'domain' => 'relationship_representation', 'status' => 'SPECIFICATION_REGISTERED', 'url' => 'https://www.w3.org/RDF/'],
        ['id' => 'W3C-OWL2', 'name' => 'Web Ontology Language 2', 'authority' => 'World Wide Web Consortium', 'scope' => 'Formal ontologies, classes, properties and axioms', 'domain' => 'ontology', 'status' => 'SPECIFICATION_REGISTERED', 'url' => 'https://www.w3.org/TR/owl2-overview/'],
        ['id' => 'W3C-PROV-O', 'name' => 'PROV-O provenance ontology', 'authority' => 'World Wide Web Consortium', 'scope' => 'Entities, activities, agents and provenance relations', 'domain' => 'provenance', 'status' => 'SPECIFICATION_REGISTERED', 'url' => 'https://www.w3.org/TR/prov-o/'],
        ['id' => 'SCHEMA-ORG', 'name' => 'Schema.org vocabulary', 'authority' => 'Schema.org community', 'scope' => 'Structured data types and properties including Person, Organization and Place', 'domain' => 'entity_vocabulary', 'status' => 'VOCABULARY_REGISTERED', 'url' => 'https://schema.org/docs/full.html'],
        ['id' => 'GS1-GLOBAL', 'name' => 'GS1 identification standards', 'authority' => 'GS1', 'scope' => 'Identification keys for products, locations, parties and logistics units', 'domain' => 'supply_chain_identity', 'status' => 'SOURCE_REGISTERED', 'url' => 'https://www.gs1.org/standards'],
    ];

    public static function listSources(?string $domain = null): array
    {
        if ($domain === null) { return self::SOURCES; }
        return array_values(array_filter(self::SOURCES, static fn(array $item): bool => $item['domain'] === $domain));
    }

    public static function getSource(string $sourceId): ?array
    {
        foreach (self::SOURCES as $item) {
            if ($item['id'] === strtoupper(trim($sourceId))) { return $item; }
        }
        return null;
    }

    public static function status(): array
    {
        return [
            'success' => true, 'owner' => 'CORE',
            'source_count' => count(self::SOURCES),
            'inventory_status' => 'INITIAL_SOURCE_REGISTER',
            'global_exhaustiveness_claimed' => false,
            'source_records_imported' => false,
            'source_urls_verified_at_runtime' => false,
            'jurisdictional_registries_expansion_pending' => true,
        ];
    }
}
