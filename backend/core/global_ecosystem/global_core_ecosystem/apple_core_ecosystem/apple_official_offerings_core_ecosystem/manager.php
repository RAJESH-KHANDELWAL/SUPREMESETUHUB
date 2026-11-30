<?php
/** Apple official offerings inventory manager; catalog only. */
final class AppleOfficialOfferingsManager
{
    public const NAME = 'APPLE OFFICIAL OFFERINGS CORE ECOSYSTEM';
    public const STATUS = 'OFFICIAL_SOURCE_CATALOG';
    private string $inventoryPath;

    public function __construct(?string $inventoryPath = null)
    {
        $this->inventoryPath = $inventoryPath ?? __DIR__ . '/official_offerings_inventory.json';
    }

    public function listInventory(): array
    {
        $contents = file_get_contents($this->inventoryPath);
        if ($contents === false) {
            throw new RuntimeException('Unable to read Apple official offerings inventory.');
        }
        return json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
    }

    public function listCategories(): array
    {
        return $this->listInventory()['categories'];
    }

    public function getCategory(string $categoryId): ?array
    {
        $categoryId = strtolower(trim($categoryId));
        if ($categoryId === '') {
            return null;
        }
        foreach ($this->listCategories() as $category) {
            if ($category['id'] === $categoryId) {
                return $category;
            }
        }
        return null;
    }

    public function listOfferings(?string $categoryId = null): array
    {
        if ($categoryId !== null) {
            $category = $this->getCategory($categoryId);
            return $category['items'] ?? [];
        }
        $items = [];
        foreach ($this->listCategories() as $category) {
            array_push($items, ...$category['items']);
        }
        return $items;
    }

    public function getOffering(string $offeringId): ?array
    {
        $offeringId = strtolower(trim($offeringId));
        if ($offeringId === '') {
            return null;
        }
        foreach ($this->listOfferings() as $offering) {
            if ($offering['id'] === $offeringId) {
                return $offering;
            }
        }
        return null;
    }

    public function status(): array
    {
        $data = $this->listInventory();
        $actualCount = array_sum(array_map(
            static fn (array $category): int => count($category['items']),
            $data['categories']
        ));
        return [
            'success' => $actualCount === $data['offering_count'],
            'name' => self::NAME,
            'status' => self::STATUS,
            'category_count' => count($data['categories']),
            'offering_count' => $actualCount,
            'inventory_count_matches' => $actualCount === $data['offering_count'],
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
