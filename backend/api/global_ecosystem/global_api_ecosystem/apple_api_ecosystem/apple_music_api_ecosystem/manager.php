<?php
/** Generic catalogue-only manager for a documented Apple API/SDK family. */
final class AppleSDKFamilyManager
{
    public const NAME = 'APPLE API / SDK FAMILY';
    public const STATUS = 'DOCUMENTATION_CATALOG_ONLY';

    private function entry(): array
    {
        $folder = basename(__DIR__);
        $path = dirname(__DIR__) . '/official_api_inventory.json';
        $contents = file_get_contents($path);
        if ($contents === false) {
            throw new RuntimeException('Unable to read Apple API inventory.');
        }
        $data = json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
        foreach ($data['entries'] as $entry) {
            if ($entry['folder'] === $folder) {
                return $entry;
            }
        }
        throw new RuntimeException('Apple API family is missing from the canonical inventory.');
    }

    public function status(): array
    {
        $entry = $this->entry();
        return [
            'success' => true,
            'ecosystem_id' => $entry['id'],
            'name' => $entry['name'],
            'family_kind' => $entry['kind'],
            'transport' => $entry['transport'],
            'status' => self::STATUS,
            'official_docs' => $entry['official_docs'],
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
