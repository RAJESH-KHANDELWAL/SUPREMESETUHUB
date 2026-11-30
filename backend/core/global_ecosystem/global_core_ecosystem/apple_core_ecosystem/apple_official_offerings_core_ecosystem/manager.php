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
        $data = json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
        return $data;
    }

    public function status(): array
    {
        $data = $this->listInventory();
        return ['success' => true, 'name' => self::NAME, 'status' => self::STATUS,
            'category_count' => $data['category_count'], 'offering_count' => $data['offering_count'],
            'live_connection_verified' => false];
    }
}
