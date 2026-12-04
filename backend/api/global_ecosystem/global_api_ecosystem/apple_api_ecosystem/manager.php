<?php
declare(strict_types=1);
/** Apple API catalog facade; reads classifications, makes no network requests. */
final class AppleAPIManager
{
    public static function inventory(): array
    {
        $path = __DIR__ . '/official_api_inventory.json';
        return json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    }
    public static function status(): array
    {
        $data = self::inventory();
        return ['success' => true, 'provider' => 'Apple', 'entry_count' => count($data['entries']),
            'live_connection_verified' => false, 'api_calls_performed' => 0];
    }
    public static function ecosystems(): array { return self::inventory()['entries']; }
    public static function getEcosystem(string $id): ?array
    {
        foreach (self::ecosystems() as $item) { if ($item['id'] === $id) { return $item; } }
        return null;
    }
}
