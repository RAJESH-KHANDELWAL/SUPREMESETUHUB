<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\API\Standards;

/** Read-only API adapter to CORE's canonical standards catalog. */
final class Manager
{
    private static function catalogPath(): string
    {
        return dirname(__DIR__, 5)
            . '/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem/standards/catalog.json';
    }

    public static function catalog(): array
    {
        $path = self::catalogPath();
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new \RuntimeException('Unable to read CORE standards catalog: ' . $path);
        }
        $document = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($document['standards'] ?? null)) {
            throw new \RuntimeException('CORE standards catalog must contain a standards array');
        }
        return $document;
    }

    public static function status(): array
    {
        $catalog = self::catalog();
        return [
            'success' => true,
            'ecosystem' => 'API',
            'component' => 'standards_adapter',
            'source_of_truth' => 'CORE',
            'catalog_id' => $catalog['catalog_id'] ?? null,
            'standard_count' => count($catalog['standards']),
            'read_only' => true,
            'write_operations_enabled' => false,
            'live_integration_verified' => false,
        ];
    }
}
