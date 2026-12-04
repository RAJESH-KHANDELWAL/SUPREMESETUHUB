<?php
declare(strict_types=1);

/** Read-only Google Cloud catalogue manager. Does not provision resources. */
final class GoogleCloudEcosystemManager
{
    public const NAME = 'GOOGLE CLOUD ECOSYSTEM';
    private static function catalog(): array
    {
        $path = __DIR__ . DIRECTORY_SEPARATOR . 'catalog.json';
        $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
        return is_array($data) ? $data : [];
    }
    public static function status(): array
    {
        $catalog = self::catalog();
        return [
            'provider' => 'Google Cloud', 'layer' => 'CLOUD', 'ecosystem' => self::NAME,
            'status' => 'OFFICIAL_CATALOGUE_SNAPSHOT_READY',
            'product_count' => $catalog['product_count'] ?? 0,
            'category_count' => $catalog['category_count'] ?? 0,
            'source_url' => $catalog['source']['url'] ?? null,
            'live_connection_verified' => false, 'credentials_configured' => false,
            'resources_provisioned' => false, 'provisioning_enabled' => false,
        ];
    }
    public static function listProducts(?string $category = null): array
    {
        $products = self::catalog()['products'] ?? [];
        if ($category === null) return $products;
        return array_values(array_filter($products, static fn(array $p): bool => ($p['category'] ?? null) === $category));
    }
}
