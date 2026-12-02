<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\Core\Quality;

/** Read-only manager for CORE taxonomy quality findings. */
final class Manager
{
    public static function catalog(): array
    {
        $path = __DIR__ . '/catalog.json';
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new \RuntimeException('Unable to read CORE taxonomy quality catalog: ' . $path);
        }
        $document = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($document['findings'] ?? null)) {
            throw new \RuntimeException('Taxonomy quality catalog must contain a findings array');
        }
        return $document;
    }

    public static function status(): array
    {
        $catalog = self::catalog();
        $open = count(array_filter(
            $catalog['findings'],
            static fn (array $finding): bool => ($finding['status'] ?? null) === 'OPEN_REVIEW'
        ));
        return [
            'success' => true,
            'ecosystem' => 'CORE',
            'component' => 'taxonomy_quality',
            'implementation_status' => 'QUALITY_AUDIT_CATALOG_ONLY',
            'catalog_id' => $catalog['catalog_id'] ?? null,
            'catalog_status' => $catalog['status'] ?? null,
            'finding_count' => count($catalog['findings']),
            'open_finding_count' => $open,
            'production_ready' => false,
            'persistence_enabled' => false,
            'write_operations_enabled' => false,
        ];
    }
}
