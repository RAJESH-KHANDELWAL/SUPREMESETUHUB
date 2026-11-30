<?php
declare(strict_types=1);
/** PHP interoperability facade for Apple Core metadata and official offerings; no Apple API calls. */
final class AppleCoreManager
{
    private static function inventory(): array
    {
        $path = __DIR__ . '/official_offerings_inventory.json';
        $contents = file_get_contents($path);
        if ($contents === false) {
            throw new RuntimeException('APPLE_CORE_INVENTORY_NOT_READABLE');
        }
        $data = json_decode($contents, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($data) || !isset($data['categories']) || !is_array($data['categories'])) {
            throw new InvalidArgumentException('APPLE_CORE_INVENTORY_SCHEMA_INVALID');
        }
        return $data;
    }

    public static function officialCategories(): array
    {
        return self::inventory()['categories'];
    }

    public static function officialOfferings(?string $categoryId = null): array
    {
        $categories = self::officialCategories();
        if ($categoryId !== null) {
            $normalized = strtolower(trim($categoryId));
            $categories = array_values(array_filter(
                $categories,
                static fn(array $category): bool => ($category['id'] ?? null) === $normalized
            ));
        }
        $result = [];
        foreach ($categories as $category) {
            foreach ($category['items'] as $item) {
                $id = (string) $item['id'];
                $slug = str_starts_with($id, 'apple_') ? substr($id, 6) : $id;
                $folder = 'apple_' . $slug . '_core_ecosystem';
                $result[] = array_merge($item, [
                    'category_id' => $category['id'],
                    'category_name' => $category['name'],
                    'folder' => $folder,
                    'core_module' => 'backend/core/global_ecosystem/global_core_ecosystem/apple_core_ecosystem/' . $folder,
                    'layer' => 'CORE',
                ]);
            }
        }
        return $result;
    }

    public static function getOfficialOffering(string $offeringId): ?array
    {
        $normalized = strtolower(trim($offeringId));
        if ($normalized === '') {
            return null;
        }
        foreach (self::officialOfferings() as $offering) {
            if ($offering['id'] === $normalized) {
                return $offering;
            }
        }
        return null;
    }

    public static function providerWorkMap(): array
    {
        $inventory = self::inventory();
        $categories = [];
        foreach ($inventory['categories'] as $category) {
            $items = [];
            foreach ($category['items'] as $item) {
                $id = (string) $item['id'];
                $slug = str_starts_with($id, 'apple_') ? substr($id, 6) : $id;
                $folder = 'apple_' . $slug . '_core_ecosystem';
                $items[] = array_merge($item, [
                    'folder' => $folder,
                    'core_module' => 'backend/core/global_ecosystem/global_core_ecosystem/apple_core_ecosystem/' . $folder,
                    'layer' => 'CORE',
                ]);
            }
            $categories[] = [
                'category_id' => $category['id'],
                'name' => $category['name'],
                'offering_count' => count($items),
                'offerings' => $items,
            ];
        }
        return [
            'success' => true,
            'provider' => 'apple',
            'provider_name' => 'Apple',
            'core_ecosystem' => 'APPLE-CORE-ECOSYSTEM',
            'official_inventory_path' => __DIR__ . '/official_offerings_inventory.json',
            'api_inventory_path' => 'backend/api/global_ecosystem/global_api_ecosystem/apple_api_ecosystem/official_api_inventory.json',
            'category_count' => count($categories),
            'offering_count' => array_sum(array_column($categories, 'offering_count')),
            'categories' => $categories,
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }

    public static function normalizeResult(array $payload): array
    {
        foreach (['success', 'ecosystem_id', 'status'] as $required) {
            if (!array_key_exists($required, $payload)) {
                throw new InvalidArgumentException('APPLE_CORE_FIELD_REQUIRED: ' . $required);
            }
        }
        if (!is_bool($payload['success']) || !is_string($payload['ecosystem_id']) || !is_string($payload['status'])) {
            throw new InvalidArgumentException('APPLE_CORE_CONTRACT_TYPE_INVALID');
        }
        return self::sanitize($payload);
    }

    public static function normalizeJson(string $json): string
    {
        $payload = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($payload)) {
            throw new InvalidArgumentException('APPLE_CORE_JSON_OBJECT_REQUIRED');
        }
        return json_encode(self::normalizeResult($payload), JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES);
    }

    public static function isLiveConnectionVerified(array $payload): bool
    {
        $normalized = self::normalizeResult($payload);
        return (($normalized['live_connection_verified'] ?? false) === true);
    }

    private static function sanitize(array $payload): array
    {
        $blocked = ['token', 'access_token', 'refresh_token', 'client_secret', 'api_key', 'secret', 'authorization', 'password', 'private_key', 'key_material'];
        $clean = [];
        foreach ($payload as $key => $value) {
            if (in_array(strtolower((string) $key), $blocked, true)) {
                continue;
            }
            if (is_array($value)) {
                $value = self::sanitize($value);
            }
            $clean[$key] = $value;
        }
        return $clean;
    }
}
