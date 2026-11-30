<?php
/** Per-offering Apple Core family manager; metadata only. */
final class AppleOfferingFamilyManager
{
    public const NAME = 'APPLE CORE OFFERING FAMILY';
    public const STATUS = 'OFFICIAL_SOURCE_CATALOG';

    private function offering(): array
    {
        $folder = basename(__DIR__);
        $slug = substr($folder, strlen('apple_'), -strlen('_core_ecosystem'));
        $candidates = [$slug, 'apple_' . $slug];
        $path = dirname(__DIR__) . '/official_offerings_inventory.json';
        $contents = file_get_contents($path);
        if ($contents === false) {
            throw new RuntimeException('Unable to read Apple official offerings inventory.');
        }
        $data = json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
        foreach ($data['categories'] as $category) {
            foreach ($category['items'] as $offering) {
                if (in_array($offering['id'], $candidates, true)) {
                    return $offering;
                }
            }
        }
        throw new RuntimeException('Apple offering is missing from the canonical inventory: ' . $folder);
    }

    public function getOffering(): array
    {
        return $this->offering();
    }

    public function status(): array
    {
        $offering = $this->offering();
        return [
            'success' => true,
            'offering_id' => $offering['id'],
            'name' => $offering['name'],
            'kind' => $offering['kind'],
            'category_mapping' => $offering['core_mapping'],
            'official_source_url' => $offering['official_source_url'],
            'regional_availability' => $offering['regional_availability'],
            'lifecycle_status' => $offering['lifecycle_status'],
            'api_relationship' => $offering['api_relationship'],
            'status' => self::STATUS,
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
