<?php
declare(strict_types=1);

/**
 * PHP interoperability facade for the global Agriculture/Food CORE metadata.
 * Python remains the canonical machine-readable official source inventory.
 */
final class AgricultureFoodNaturalResourcesHumanAnimalCoreManager
{
    public const ECOSYSTEM_ID = 'GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM';

    /** @return array<string, mixed> */
    public function officialInventoryMetadata(): array
    {
        return [
            'source_authority' => 'Food and Agriculture Organization of the United Nations (FAO)',
            'classification_note' => 'FAO thematic areas and FAOSTAT data domains are distinct official source classifications.',
            'sources' => [
                'fao_thematic_areas' => 'https://www.fao.org/themes/en',
                'faostat' => 'https://www.fao.org/faostat/en/',
                'faostat_domain_reference' => 'https://www.fao.org/family-farming/data-sources/en/',
            ],
            'catalogue_implementation' => 'official_domain_catalog.py',
            'live_data_verified' => false,
            'provider_connections_verified' => false,
        ];
    }

    /** @param array<string, mixed> $payload
     *  @return array<string, mixed>
     */
    public function normalizeStatus(array $payload): array
    {
        return [
            'ecosystem_id' => self::ECOSYSTEM_ID,
            'success' => (bool)($payload['success'] ?? false),
            'status' => (string)($payload['status'] ?? 'UNKNOWN'),
            'official_inventory' => $this->officialInventoryMetadata(),
            'live_data_verified' => false,
            'provider_connections_verified' => false,
        ];
    }
}
